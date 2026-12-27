"""US9110231B2/embodiment-6: eleven-element f/1.46 camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 43.1737
EPD = 1.0 / 1.46

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A12
    (1.2486, 0.0601, (1.58913, 61.3)),
    (0.7487, 0.7286, None),
    (-2.7607, 0.0515, (1.64769, 33.8)),
    (2.5187, 0.2194, (2.001, 29.1)),
    (-2.1962, 0.0217, None),
    (-1.7847, 0.0515, (1.58144, 40.9)),
    (3.7051, 0.0594, None),
    (1.1232, 0.257, (1.91082, 35.2)),
    (-1.8513, 0.0344, (1.78472, 25.7)),
    (0.7227, 0.2085, (1.816, 46.7)),
    (-13.9699, 0.0644, None),
    (0.0, 0.2987, None),
    (-2.5038, 0.0387, (2.00178, 19.3), 0.0, -8.73195e-01, -7.86743e-01, -6.38964e+00, -9.61505e+00, 1.00121e+01),
    (-9.0871, 0.0319, None),
    (-42.2874, 0.4347, (1.91082, 35.2)),
    (-0.7908, 0.0445, None),
    (-1.1751, 0.4174, (1.54814, 45.8)),
    (-0.9089, 0.1132, None),
    (-0.6965, 0.043, (2.00178, 19.3), -0.464708, -8.89109e-01, 5.61149e+00, -1.1794e+01, 6.81379e+00, -2.12358e-01),
    (-4.2365, 0.172937, None, 25.7249, -9.92009e-01, 3.12457e+00, -4.90657e+00, 1.32791e+00, 1.74827e+00),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 12:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
