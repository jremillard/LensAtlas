"""US10191253B2/example-7: 13-element 25.77 mm f/1.29 camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 24.435

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A8
    (848.636, 1.5, (1.48749, 70.23)),
    (26.057, 1.34, None),
    (30.008, 4.14, (2.001, 29.13)),
    (79.152, 0.4, None),
    (31.332, 3.61, (2.00069, 25.46)),
    (72.289, 1.5, (1.58144, 40.75)),
    (14.571, 10.23, None),
    (-26.712, 1.5, (1.85478, 24.8)),
    (34.227, 8.21, (1.6968, 55.53)),
    (-37.482, 0.2, None),
    (52.231, 5.56, (1.6968, 55.53)),
    (-44.033, 0.2, None),
    (30.054, 3.96, (1.43875, 94.93)),
    (169.005, 1.03, None),
    (0.0, 2.9, None),  # 15, stop
    (1643.12, 1.2, (1.7432, 49.34), 0.0, -1.06473e-05, 2.88989e-08, -8.90399e-12),
    (24.933, 9.15, None, 0.0, -2.82395e-06, 9.74767e-09, 1.85663e-12),
    (-933.181, 3.97, (1.72916, 54.68)),
    (-31.002, 0.2, None),
    (22.554, 5.95, (2.001, 29.13)),
    (-178.529, 1.2, (1.85478, 24.8)),
    (17.042, 2.82, None),
    (59.139, 2.97, (1.72916, 54.68)),
    (-698.477, 11.56, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=25.77 / 1.29)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 15:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
fod = opm["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "ih": abs(float(ray[-1][0][1]))}))
