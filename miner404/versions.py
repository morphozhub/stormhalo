"""The plan: two drafts start two lineages, three rewrites each, a view-by-view pick, then the picked lineage alone."""
from .pipeline import Draft, StagePlan, Step

SOL, ASTRA = "gpt-6.2-sol", "gpt-6.2-astra"
XHIGH = ((SOL, "xhigh"),)
HIGH = ((SOL, "high"),)
BACK = (SOL, "high")  # marks a rewrite that is skipped, not lowered, when it does not fit the budget

RAISED = (" Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
          " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo, and give every"
          " board, plate, band, ring, strap and cushion the thickness the photo shows relative to its width.")
RAISED_CHECK = (" Also check that raised decorations stand out as real geometry and that boards, plates, bands and cushions have the"
                " photo's thickness.")
SEE_THROUGH = (" Also make glass, clear plastic, mesh and other see-through parts look as they do in the photo: visible edges and rims,"
               " the right tint and reflections, and enough opacity that they do not fade into the background.")
LETTERING = (" Also reproduce every piece of text, number, scale mark and engraving the photo shows, legibly, at the photo's size"
             " and place.")
DETAILS = (" Before anything else, compare the reference photo with the current model for small visible details that the model"
           " leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose"
           " and colours as they are.")

ACTIVE_PLAN = StagePlan(
    drafts=(
        Draft(start="plain", model=SOL, effort="high"),
        Draft(start="plain", model=ASTRA, effort="high"),
    ),
    steps=(
        # both lineages
        Step(rewrites=XHIGH, focus=("shape",), fallback=BACK, info=("gate",), nudge=RAISED),
        Step(rewrites=XHIGH, focus=("shape",), fallback=BACK, info=("gate",), nudge=RAISED_CHECK),
        Step(rewrites=HIGH, focus=("details",), info=("gate",)),
        # the picked lineage
        Step(rewrites=HIGH, focus=("materials",), info=("gate",), nudge=SEE_THROUGH),
        Step(rewrites=HIGH, focus=("texture",), info=("gate",), nudge=LETTERING),
        Step(rewrites=XHIGH, fallback=BACK, info=("gate",), nudge=DETAILS),
        Step(rewrites=XHIGH, fallback=BACK, info=("gate",), nudge=DETAILS),
        Step(rewrites=XHIGH, fallback=BACK, info=("gate",), nudge=DETAILS),
        Step(rewrites=XHIGH, fallback=BACK, info=("gate",), nudge=DETAILS),
        Step(rewrites=XHIGH, fallback=BACK, info=("gate",), nudge=DETAILS),
    ),
    draft_keep=2,
    merge_rounds=0,
    narrow_at=3,  # the pick between the two lineages comes before the fourth step
    pick=(ASTRA, "low"),
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)

PLANS = {"a": ACTIVE_PLAN}
ACTIVE = "a"
