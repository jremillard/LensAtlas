"""US8767320B2/table-1: five-element endoscope lens. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 72.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.619, (1.883, 40.8)),
    (0.682, 0.199, None),
    (1.61, 0.724, (1.84666, 23.8)),
    (0.0, 0.0, None),
    (0.0, 0.086, None),  # stop
    (-3.174, 0.769, (1.883, 40.8)),
    (-1.13, 0.246, None),
    (14.325, 0.286, (1.92286, 18.9)),
    (1.585, 1.838, (1.7725, 49.6)),
    (-2.53, 1.002, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, -0.100972, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.179 / 5.7)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 5:
        sm.set_stop()
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
