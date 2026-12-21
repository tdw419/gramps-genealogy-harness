# Plugin registration for the Genealogy Research Harness gramplet.
from gramps.gen.const import VERSION

register(GRAMPLET,
    id="GenealogyHarness",
    name="Genealogy Research Harness",
    description=("Two-tier AI research harness: dispatches a research agent "
                 "on the active person's subtree, gates every proposed fact "
                 "(source URL required, fill-empty-only, strict person match), "
                 "then applies gate-passed facts with receipts."),
    version="1.0.0",
    gramps_target_version=".".join(VERSION.split(".")[:2]),
    status=STABLE,
    fname="gramplet.py",
    gramplet="GenealogyHarnessGramplet",
)
