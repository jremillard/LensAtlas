"""US11314066B2/example-5: 16-element 22.7 mm wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 45.74
EPD = 22.7 / 2.92

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (3049.4158, 2.0, (1.84666, 23.8)),
    (109.934, 7.861, (1.816, 46.59)),
    (-1409.8119, 0.2, None),
    (101.3915, 6.059, (1.816, 46.59)),
    (503.441, 2.0, None),
    (239.3378, 1.3, (1.816, 46.59), 0.0, 8.90328e-07, -2.96841e-09, 5.16084e-12, -3.05458e-15),
    (22.0458, 9.224, None),
    (-40.1436, 1.3, (1.7725, 49.62)),
    (-121.4951, 0.2, None),
    (-196.1454, 4.421, (1.95, 29.37)),
    (-34.6549, 1.015, None),
    (-29.7495, 1.3, (1.59349, 67.0)),
    (-185.4662, 35.154, None),
    (0.0, 0.2, None),  # 14, stop
    (47.068, 3.025, (1.883, 40.66)),
    (271.9137, 10.13, None),
    (176.7677, 2.592, (1.59319, 67.9)),
    (-179.04, 0.2, None),
    (86.4232, 5.895, (1.59319, 67.9)),
    (-27.4209, 1.0, (1.95, 29.37)),
    (-41.6214, 4.461, None),
    (-33.9616, 1.0, (1.72825, 28.38)),
    (151.3178, 0.2, None),
    (84.0645, 3.506, (1.71999, 50.27)),
    (-174.4171, 20.335, None),
    (140.7071, 4.753, (1.54814, 45.78)),
    (-72.5378, 2.986, None, 0.0, 2.61448e-06, 8.65353e-09, -3.00982e-11, 4.50822e-14),
    (-60.386, 1.3, (1.7495, 35.25), 0.0, -6.11667e-06, 9.18242e-09, -3.76607e-11, 4.75789e-14),
    (326.8097, 1.986, None),
    (45.0, 7.77, (1.64, 60.19)),
    (459.8861, 14.081355, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 14:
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
print(json.dumps({"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}))
