"""US12055682B2/embodiment-1: eight-element lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 21.2

L1 = L3 = (1.55, 64.1)
L2 = L5 = (1.65, 23.5)
L4 = L6 = (1.66, 21.5)
L7 = (1.5554, 41.96)
L8 = (1.5346, 55.69)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.762, None),
    (3.197, 1.033, L1, -0.38819, 4.1355e-04, -9.5405e-05, 1.0578e-04, -1.2254e-04, 6.8795e-05, -2.3812e-05, 4.7961e-06, -5.13e-07, 2.2837e-08),
    (13.653, 0.167, None, -36.256, -6.0324e-05, -1.09e-03, 1.3574e-03, -6.2225e-04, 1.6633e-04, -2.8666e-05, 3.373e-06, -2.7648e-07, 1.2907e-08),
    (-108.724, 0.25, L2, -3.7055, 1.8015e-02, -8.9734e-03, 8.4102e-03, -4.7818e-03, 1.8618e-03, -4.8449e-04, 8.0063e-05, -7.7045e-06, 3.3401e-07),
    (39.662, 0.157, None, 338.7, 1.9319e-02, -1.355e-02, 1.4793e-02, -9.5691e-03, 4.1685e-03, -1.1812e-03, 2.0795e-04, -2.108e-05, 9.5756e-07),
    (4.555, 0.628, L3, -5.7426, 2.9555e-03, -8.0251e-03, 1.0805e-02, -7.3173e-03, 3.2639e-03, -8.9655e-04, 1.4076e-04, -1.0905e-05, 2.6873e-07),
    (8.936, 0.232, None, -116.6, 1.5089e-02, -1.8997e-02, 1.8053e-02, -1.2253e-02, 5.7226e-03, -1.6114e-03, 2.2991e-04, -8.854e-06, -7.7608e-07),
    (25.876, 0.3, L4, -495.07, 7.7317e-03, -1.1503e-02, 1.4346e-02, -1.1547e-02, 6.2589e-03, -2.0917e-03, 3.8464e-04, -3.239e-05, 6.5567e-07),
    (5.229, 0.498, None, -3.2643, 5.5627e-03, -8.4427e-03, 1.2484e-02, -1.0268e-02, 6.3283e-03, -2.5249e-03, 6.324e-04, -9.2873e-05, 6.1629e-06),
    (30.959, 0.785, L5, -200.0, -1.2826e-02, -2.4784e-03, 3.1462e-03, -1.4234e-03, 8.0595e-04, -2.6675e-04, 5.5868e-05, -8.1311e-06, 5.6205e-07),
    (-31.157, 0.664, None, 248.27, -1.6406e-02, -2.7648e-03, 3.1662e-03, -1.7475e-03, 8.8322e-04, -3.3792e-04, 8.4436e-05, -1.2723e-05, 8.5379e-07),
    (-10.304, 0.561, L6, 27.966, -2.0094e-02, -8.7094e-03, 6.2146e-03, -3.6052e-03, 2.0441e-03, -9.4644e-04, 2.9248e-04, -5.3922e-05, 4.6247e-06),
    (-7.622, 0.821, None, 7.6747, -1.1303e-02, -9.2933e-03, 6.5281e-03, -2.7362e-03, 9.288e-04, -2.6926e-04, 5.8224e-05, -7.7923e-06, 4.9931e-07),
    (-12.526, 0.778, L7, 20.255, 1.5656e-02, -2.7774e-02, 1.3545e-02, -5.3966e-03, 1.9524e-03, -5.8423e-04, 1.195e-04, -1.4111e-05, 7.1999e-07),
    (92.081, 0.191, None, -200.0, 4.065e-02, -2.8542e-02, 1.0456e-02, -2.4197e-03, 3.6402e-04, -3.5328e-05, 2.0856e-06, -6.4908e-08, 7.2752e-10),
    (6.973, 0.599, L8, -64.467, -2.0927e-02, 3.0133e-03, -1.593e-04, 6.9086e-05, -2.4318e-05, 2.9597e-06, -1.0542e-07, -2.9868e-09, 1.6928e-10),
    (3.515, 0.35, None, -17.132, -3.3714e-02, 8.5155e-03, -2.6044e-03, 7.3001e-04, -1.6338e-04, 2.6027e-05, -2.6916e-06, 1.6039e-07, -4.1245e-09),
    (0.0, 0.21, (1.52, 64.1)),
    (0.0, 1.107, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=8.874 / 2.0)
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
