# =============================================================================
# HYDRA-UMC-LOCAL-TECHNICIAN - tests/unit/test_contracts_edges.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Each refusal of the five contract validators, one field at a time: a valid payload is damaged in one place and the error must name that place."""
import json
import unittest
from pathlib import Path

from hydra_umc_local_technician.contracts import ContractValidationError, validate

FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"


def _load(stem: str) -> dict:
    return json.loads((FIXTURES / f"{stem}.valid.json").read_text(encoding="utf-8"))


class ContractRefusalEdgeTests(unittest.TestCase):
    def _refused(self, contract: str, stem: str, field: str, value, expect: str) -> None:
        payload = _load(stem)
        payload[field] = value
        with self.assertRaises(ContractValidationError) as ctx:
            validate(contract, payload)
        self.assertIn(expect, str(ctx.exception))

    def test_a_tool_request_with_another_schema_version_is_refused(self):
        for value in ("2.0", "1", 1.0, None):
            with self.subTest(value=value):
                self._refused("ToolRequest", "tool_request", "schemaVersion", value, "schemaVersion")

    def test_a_tool_request_whose_arguments_are_not_an_object_is_refused(self):
        for value in ([], "x", None, 3):
            with self.subTest(value=value):
                self._refused("ToolRequest", "tool_request", "arguments", value, "arguments must be an object")

    def test_a_tool_request_with_an_unknown_risk_level_is_refused(self):
        for value in ("", "catastrophic", None, 2):
            with self.subTest(value=value):
                self._refused("ToolRequest", "tool_request", "riskLevel", value, "riskLevel must be one of")

    def test_a_blank_or_non_text_string_field_is_refused(self):
        for field in ("requestId", "tool", "actor", "reason"):
            for value in ("", None, 7, ["a"]):
                with self.subTest(field=field, value=value):
                    self._refused("ToolRequest", "tool_request", field, value, f"{field} must be a non-empty string")

    def test_a_tool_result_with_an_unknown_status_is_refused(self):
        for value in ("OK", "", None, "success"):
            with self.subTest(value=value):
                self._refused("ToolResult", "tool_result", "status", value, "status must be one of")

    def test_a_tool_result_whose_output_is_not_an_object_is_refused(self):
        for value in ([], "text", None):
            with self.subTest(value=value):
                self._refused("ToolResult", "tool_result", "output", value, "output must be an object")

    def test_a_tool_result_whose_evidence_is_not_a_string_is_refused(self):
        for value in (None, 5, ["a"], {}):
            with self.subTest(value=value):
                self._refused("ToolResult", "tool_result", "evidence", value, "evidence must be a string")

    def test_a_tool_result_with_an_unusable_duration_is_refused(self):
        for value in (-1, -0.001, True, False, "5", None, [1], float("-inf")):
            with self.subTest(value=value):
                self._refused("ToolResult", "tool_result", "durationMs", value, "durationMs must be a finite, non-negative number")

    def test_a_zero_duration_is_accepted(self):
        payload = _load("tool_result")
        payload["durationMs"] = 0
        validate("ToolResult", payload)

    def test_an_error_code_that_is_not_text_or_null_is_refused(self):
        for value in (5, ["E"], {}, True):
            with self.subTest(value=value):
                self._refused("ToolResult", "tool_result", "errorCode", value, "errorCode must be a string or null")
        payload = _load("tool_result")
        payload["errorCode"] = None
        validate("ToolResult", payload)

    def test_an_optional_tool_name_must_be_text_when_present(self):
        payload = _load("tool_result")
        payload["tool"] = "service.status"
        validate("ToolResult", payload)
        for value in ("", None, 3):
            with self.subTest(value=value):
                self._refused("ToolResult", "tool_result", "tool", value, "tool must be a non-empty string")

    def test_a_signature_that_is_not_64_lowercase_hex_digits_is_refused(self):
        good = "ab" * 32
        payload = _load("tool_result")
        payload["signature"] = good
        validate("ToolResult", payload)
        for value in ("", "ab" * 31, "ab" * 33, "AB" * 32, "g" * 64, None, 12, ["a"]):
            with self.subTest(value=value):
                self._refused("ToolResult", "tool_result", "signature", value, "signature must be a 64-digit lowercase hexadecimal")

    def test_a_proposal_with_an_unknown_risk_is_refused(self):
        for value in ("", "none", None):
            with self.subTest(value=value):
                self._refused("MaintenanceProposal", "maintenance_proposal", "risk", value, "risk must be one of")

    def test_a_proposal_needs_cited_evidence_and_steps(self):
        for field in ("citedEvidence", "steps"):
            with self.subTest(field=field):
                self._refused("MaintenanceProposal", "maintenance_proposal", field, [], f"{field} must have at least 1 item(s)")

    def test_a_proposal_list_that_is_not_a_list_is_refused(self):
        for field in ("citedEvidence", "steps", "preChecks", "expectedChanges", "explicitLimits"):
            for value in ("text", None, {"a": 1}, ("a",)):
                with self.subTest(field=field, value=value):
                    self._refused("MaintenanceProposal", "maintenance_proposal", field, value, f"{field} must be a list")

    def test_a_proposal_may_leave_its_checks_and_limits_empty(self):
        payload = _load("maintenance_proposal")
        for field in ("preChecks", "expectedChanges", "explicitLimits"):
            payload[field] = []
        validate("MaintenanceProposal", payload)

    def test_a_proposal_confirmation_flag_must_be_a_real_boolean(self):
        for value in ("true", 1, 0, None):
            with self.subTest(value=value):
                self._refused("MaintenanceProposal", "maintenance_proposal", "confirmationRequired", value, "confirmationRequired must be a real boolean")

    def test_a_proposal_rollback_must_be_text(self):
        self._refused("MaintenanceProposal", "maintenance_proposal", "rollback", "", "rollback must be a non-empty string")

    def test_a_list_entry_that_is_not_text_names_its_index_and_type(self):
        payload = _load("maintenance_proposal")
        payload["preChecks"] = ["fine", None]
        with self.assertRaises(ContractValidationError) as ctx:
            validate("MaintenanceProposal", payload)
        self.assertIn("preChecks[1] must be a string, got NoneType", str(ctx.exception))

    def test_an_evidence_bundle_whose_versions_are_not_an_object_is_refused(self):
        for value in ([], "1.0", None):
            with self.subTest(value=value):
                self._refused("EvidenceBundle", "evidence_bundle", "componentVersions", value, "componentVersions must be an object")

    def test_an_evidence_bundle_needs_reproduction_steps(self):
        self._refused("EvidenceBundle", "evidence_bundle", "reproductionSteps", [], "reproductionSteps must have at least 1 item(s)")

    def test_an_evidence_bundle_text_fields_must_not_be_blank(self):
        for field in ("impact", "checksum", "localValidationResult"):
            with self.subTest(field=field):
                self._refused("EvidenceBundle", "evidence_bundle", field, "", f"{field} must be a non-empty string")

    def test_an_evidence_bundle_may_have_empty_logs_and_tests(self):
        payload = _load("evidence_bundle")
        for field in ("relevantManifests", "redactedLogExcerpts", "failedTests", "actionsAttempted"):
            payload[field] = []
        validate("EvidenceBundle", payload)

    def test_a_report_whose_target_is_not_an_object_is_refused(self):
        for value in ([], "x", None):
            with self.subTest(value=value):
                self._refused("PatchVerificationReport", "patch_verification_report", "testedTarget", value, "testedTarget must be an object")

    def test_a_report_target_without_one_of_its_fields_is_refused(self):
        for field in ("package", "commit", "version"):
            with self.subTest(field=field):
                payload = _load("patch_verification_report")
                payload["testedTarget"][field] = ""
                with self.assertRaises(ContractValidationError) as ctx:
                    validate("PatchVerificationReport", payload)
                self.assertIn(f"{field} must be a non-empty string", str(ctx.exception))

    def test_a_report_with_an_unknown_result_is_refused(self):
        for value in ("pass", "", None, "PASSED"):
            with self.subTest(value=value):
                self._refused("PatchVerificationReport", "patch_verification_report", "result", value, "result must be one of")
        for value in ("passed", "failed", "inconclusive"):
            payload = _load("patch_verification_report")
            payload["result"] = value
            validate("PatchVerificationReport", payload)

    def test_a_report_flags_must_be_real_booleans(self):
        for field in ("rollbackExecuted", "promotionRecommended"):
            for value in (0, 1, "false", None):
                with self.subTest(field=field, value=value):
                    self._refused("PatchVerificationReport", "patch_verification_report", field, value, f"{field} must be a real boolean")

    def test_a_missing_field_error_lists_every_missing_field(self):
        payload = _load("patch_verification_report")
        del payload["result"]
        del payload["preCheck"]
        with self.assertRaises(ContractValidationError) as ctx:
            validate("PatchVerificationReport", payload)
        self.assertIn("preCheck", str(ctx.exception))
        self.assertIn("result", str(ctx.exception))

    def test_the_optional_fields_of_a_tool_result_are_not_extra_for_another_contract(self):
        payload = _load("tool_request")
        payload["signature"] = "ab" * 32
        with self.assertRaises(ContractValidationError) as ctx:
            validate("ToolRequest", payload)
        self.assertIn("unexpected field(s): signature", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
