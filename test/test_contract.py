"""The checks every Thalovant skill keeps: locales complete, packaging sound."""
import re
from pathlib import Path

from thalovant_skillkit.checks import check_all


def test_the_skill_keeps_its_contracts():
    assert check_all(Path(__file__).parents[1]) == []


def test_a_release_stores_no_token_and_only_its_upload_can_prove_who_it_is():
    """The marketplace takes the run's own GitHub identity.
    The job that builds and tests runs this repository's code: it must not be able to ask for one."""
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/release.yml").read_text(encoding="utf-8")
    assert re.search(r"\bsecrets\b", workflow) is None
    head, body = workflow.split("\njobs:\n", 1)
    # What a job that names no permission inherits: reading, and nothing after it.
    assert re.search(r"(?m)^permissions:\n  contents: read\n(?! )", head)
    assert "write-all" not in workflow
    jobs = re.split(r"(?m)^  (?=[a-z-]+:$)", body)[1:]
    assert {job.split(":", 1)[0] for job in jobs if "id-token: write" in job} == {"marketplace"}
