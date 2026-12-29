#!/usr/bin/env node
/**
 * Takes the screenshots of the README: the real read-only web page (`serve`) in a headless Microsoft Edge, over a throw-away data folder with made-up
 * tool results, an evidence bundle and a maintenance proposal. No tool is run, nothing of this computer is read and nothing is sent to any network.
 * Copyright (C) 2026 JuanenRac (Electro Hobby 3D). GPL-3.0-or-later.
 *
 *   node tools/capture_screenshots.mjs [--out DIR]
 *
 * It needs Edge and Playwright, which it takes from PLAYWRIGHT_DIR (a folder that has node_modules/@playwright/test) or from ./node_modules, and the
 * Python of the project (HYDRA_UMC_PYTHON, default `py` on Windows and `python3` elsewhere). The browser has no window.
 */
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const require = createRequire(path.join(process.env.PLAYWRIGHT_DIR ?? repo, "package.json"));
const { chromium } = require("@playwright/test");
const outIndex = process.argv.indexOf("--out");
const out = path.resolve(outIndex > 0 ? process.argv[outIndex + 1] : path.join(repo, "images", "screenshots"));
fs.mkdirSync(out, { recursive: true });

const work = fs.mkdtempSync(path.join(os.tmpdir(), "technician-shots-"));
const put = (store, id, value) => {
  fs.mkdirSync(path.join(work, store), { recursive: true });
  fs.writeFileSync(path.join(work, store, `${id}.json`), JSON.stringify(value, null, 2));
};
const result = (id, tool, status, output, evidence, minute) =>
  put("tool-results", id, { requestId: id, tool, status, output, evidence, timestamp: `2030-01-15T08:${minute}:00Z`, durationMs: 120, toolVersion: "1.0", errorCode: null });
result("check-001-services", "service.status", "ok", { service: "hydra-umc-server", activeState: "inactive", subState: "failed" }, "systemctl show hydra-umc-server: ActiveState=failed", "02");
result("check-002-storage", "storage.usage", "ok", { path: "/var/lib/hydra-umc", usedPercent: 93, freeGiB: 4 }, "statvfs: 93 % used", "03");
result("check-003-port", "network.port_status", "ok", { port: 3000, listening: false }, "no listener on port 3000", "04");
result("check-004-temperature", "system.temperature", "ok", { celsius: 58.5 }, "thermal zone 0: 58.5 C", "05");
put("evidence", "incident-server-down", {
  componentVersions: { "HYDRA-UMC-SERVER": "example" }, relevantManifests: ["HYDRA-UMC-SERVER"],
  redactedLogExcerpts: ["hydra-umc-server.service: Main process exited, status=1/FAILURE", "Error: ENOSPC: no space left on device"],
  reproductionSteps: ["Start the service", "Read the journal"], failedTests: [], impact: "The web interface does not answer.",
  actionsAttempted: ["service.status", "storage.usage", "network.port_status"], checksum: "example-checksum", date: "2030-01-15", localValidationResult: "not validated on hardware",
});
put("proposals", "free-disk-space", {
  diagnosis: "The data disk is almost full, so the server stops when it writes its state.", citedEvidence: ["check-001-services", "check-002-storage"],
  scope: "hydra-umc-server on the example bench", risk: "reversible_operation", steps: ["Move old log archives to another disk", "Start the service again"],
  preChecks: ["The other disk is mounted"], expectedChanges: ["Disk use goes down", "Port 3000 listens"], rollback: "Move the archives back.",
  confirmationRequired: true, explicitLimits: ["Does not delete any file"],
});

const python = process.env.HYDRA_UMC_PYTHON ?? (process.platform === "win32" ? "py" : "python3");
const server = spawn(python, ["-u", "-m", "hydra_umc_local_technician.cli", "serve", "--port", "0", "--data-dir", work], {
  cwd: repo, env: { ...process.env, PYTHONPATH: path.join(repo, "src") }, stdio: ["ignore", "pipe", "inherit"],
});
let browser;
try {
  const origin = await new Promise((resolve, reject) => {
    server.on("error", reject);
    server.on("exit", code => reject(new Error(`serve ended with ${code}`)));
    server.stdout.on("data", chunk => { const found = /http:\/\/127\.0\.0\.1:\d+/.exec(String(chunk)); if (found) resolve(found[0]); });
  });
  browser = await chromium.launch({ channel: process.env.HYDRA_SHOTS_CHANNEL ?? "msedge", headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, colorScheme: "dark", locale: "en-US" });
  await page.goto(origin + "/");
  const nav = page.locator("#nav button");
  await nav.first().waitFor();
  // the order of the sections of the page: tools, tool-results, evidence, proposals
  for (const [name, section, item] of [["tools", 0, null], ["tool-results", 1, 0], ["proposals", 3, 0]]) {
    await nav.nth(section).click();
    await page.locator("#list li").first().waitFor();
    if (item !== null) await page.locator("#list li").nth(item).locator("button, a").first().click();
    await page.waitForTimeout(600);
    const file = path.join(out, `${name}.png`);
    await page.screenshot({ path: file });
    console.log("wrote", file);
  }
} finally {
  await browser?.close();
  server.removeAllListeners("exit");
  server.kill();
  fs.rmSync(work, { recursive: true, force: true });
}
