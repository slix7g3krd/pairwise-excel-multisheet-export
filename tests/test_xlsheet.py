import pytest
import fullstack.xlsheet as mod

CASES = [
    ("xls_dimension_split", (1,)),
    ("xls_name_truncate", (1,)),
    ("xls_amount_format", (1,)),
    ("xls_encoding_keep", (1,)),
    ("xls_batch_limit", (1,)),
    ("xls_progress_hint", (1,)),
    ("load_xlsheet", (1,)),
    ("build_xlsheet", (1,)),
    ("render_xlsheet", (1,)),
    ("validate_xlsheet", (1,)),
    ("metrics_xlsheet", (1,)),
    ("audit_xlsheet", (1,)),
    ("fallback_xlsheet", (1,)),
    ("determinism_xlsheet", (1,)),
    ("replay_xlsheet", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
