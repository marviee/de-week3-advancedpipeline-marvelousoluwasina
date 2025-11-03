import textwrap
from pathlib import Path
from omnicart_pipeline.pipeline.config import ConfigManager


def test_config_manager_reads_values(tmp_path):
    cfg = tmp_path / "pipeline.cfg"
    cfg.write_text(textwrap.dedent("""
        [api]
        base_url = https://example.com
        limit = 10
        timeout = 7
    """).strip())

    cm = ConfigManager(str(cfg))
    assert cm.get("api", "base_url") == "https://example.com"
    assert cm.getint("api", "limit") == 10
    assert cm.getint("api", "timeout") == 7
