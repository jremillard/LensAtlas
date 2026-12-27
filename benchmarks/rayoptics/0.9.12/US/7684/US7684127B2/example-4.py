"""US7684127B2/example-4: five-element 1.92 mm fisheye-type wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 78.8

ROWS = [  # radius (0 is flat), thickness, glass
    (22.39, 1.3, (1.7725, 49.6)),
    (4.45, 1.69, None),
    (7.5, 0.8, (1.8348, 42.7)),
    (2.85, 5.32, None),
    (8.54, 2.47, (1.7999, 29.8)),
    (-11.84, 1.0, None),
    (0.0, 1.47, None),  # 7, stop
    (5.76, 2.05, (1.713, 53.9)),
    (-2.6, 0.8, (1.9229, 18.9)),
    (-9.45, 3.21, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.5, None),
]


def build(rows):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.92 / 2.0)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 7:
            sm.set_stop()
    opm.update_model()
    return opm


lens = build(ROWS)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
try:
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = float("nan")
# Cut after the last curved surface: the back focus with the plate taken out.
out = {
    "f": lens["analysis_results"]["parax_data"].fod.efl,
    "bf": build(ROWS[:10])["analysis_results"]["parax_data"].fod.bfl,
    "ih": height,
}
print(json.dumps(out))
