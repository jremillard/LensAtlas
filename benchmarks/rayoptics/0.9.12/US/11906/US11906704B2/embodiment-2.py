"""US11906704B2/embodiment-2: six-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 54.0
EPD = 2.883 / 2.15

L1 = L4 = (1.67, 19.39)
L2 = (1.6501, 21.44)
L3 = (1.5444, 55.82)
L5 = (1.5346, 55.69)
L6 = (1.661, 20.53)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -1.294, None),
    (-3.955, 0.364, L1, 1.7382, 1.4559e-01, -6.3671e-02, 2.8021e-02, -9.4846e-03, 2.0877e-03, -2.6238e-04, 1.4571e-05),
    (-8.272, 0.73, None, 28.265, 1.7707e-01, -5.3552e-02, 1.6339e-02, 7.8331e-03, -9.5114e-03, 3.3545e-03, -3.0642e-04),
    (1.594, 0.257, L2, 0.28256, 6.0313e-02, -3.9893e-02, 3.9372e-02, -5.9066e-02, -9.3573e-02, 2.1258e-01, -2.0282e-01),
    (1.762, 0.331, None, 3.1922, 1.5637e-02, -3.6604e-02, -2.2277e-01, 1.0494e+00, -3.326e+00, 4.7674e+00, -3.1087e+00),
    (4.126, 0.706, L3, 19.699, -4.8347e-02, -5.127e-02, -4.3857e-02, 2.4573e-01, -8.8943e-01, 1.2617e+00, -6.735e-01),
    (-1.938, 0.289, None, 1.2541, -9.5765e-02, 9.2951e-02, -9.0276e-02, -1.1997e-01, 4.5857e-01, -5.4374e-01, 2.4196e-01),
    (18.73, 0.259, L4, 99.846, -2.8762e-01, 1.925e-01, -1.8929e-01, 1.8445e-01, -1.604e-01, 1.1734e-01, -3.6102e-02, 4.8964e-04),
    (4.735, 0.769, None, -85.416, -9.2648e-02, 1.1327e-02, 1.1425e-01, -1.9979e-01, 1.9073e-01, -1.0816e-01, 3.5136e-02, -5.0681e-03),
    (-1.932, 0.75, L5, -6.7094, -1.0851e-01, 8.2901e-02, -3.5736e-02, 6.3883e-02, -7.5849e-02, 4.6726e-02, -1.6065e-02, 2.9466e-03, -2.247e-04),
    (-0.852, 0.242, None, -4.0045, -2.2602e-01, 2.7001e-01, -3.0108e-01, 2.7502e-01, -1.715e-01, 7.0945e-02, -1.8472e-02, 2.7009e-03, -1.6743e-04),
    (2.148, 0.3, L6, -12.975, -1.701e-01, 5.6778e-02, 6.2218e-03, -3.3308e-02, 2.377e-02, -8.84e-03, 1.796e-03, -1.6893e-04, 4.073e-06),
    (0.774, 0.5, None, -4.1502, -1.2671e-01, 7.9966e-02, -3.7824e-02, 1.2425e-02, -2.7809e-03, 4.1175e-04, -3.8533e-05, 2.0638e-06, -4.8124e-08),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.168, None),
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
    if i == 1:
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
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
