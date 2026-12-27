"""US11751754B2/example-4: 11-element 0.98 mm lens with a long rear block. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 6.1
EPD = 0.98 / 4.43

ROWS = [  # radius (0 is flat), thickness, glass
    (0.0, 0.31, (1.883, 40.76)),
    (1.185, 1.4966, None),
    (-2.5987, 0.2782, (1.883, 40.76)),
    (1.8543, 0.8726, (1.80518, 25.42)),
    (-3.1589, 0.4373, None),
    (-4.4343, 0.5238, (1.51633, 64.14)),
    (-2.0077, 0.2805, (1.883, 40.76)),
    (-2.1264, 1.57194, None),
    (0.0, 0.0, None),  # 9, stop
    (2.2209, 0.4113, (1.48749, 70.23)),
    (-2.6888, 0.2805, (1.74077, 27.79)),
    (-16.1353, 0.2103, None),
    (-9.7228, 0.2805, (1.48749, 70.23)),
    (1.9879, 0.1414, None),
    (2.9777, 0.7659, (1.51742, 52.43)),
    (-1.6381, 0.2805, (1.95906, 17.47)),
    (-2.4236, 0.0542, None),
    (0.0, 0.2828, (1.744, 44.78)),
    (-8.2626, 0.6812, None),
    (0.0, 5.2147, (1.63854, 55.38)),
    (0.0, -0.054355, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 9:
        sm.set_stop()
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
fod = opm["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "ih": abs(float(ray[-1][0][1]))}))
