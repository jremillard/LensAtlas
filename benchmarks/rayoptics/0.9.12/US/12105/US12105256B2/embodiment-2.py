"""US12105256B2/embodiment-2: nine-element lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 45.1

L1 = L3 = L8 = L9 = (1.545, 55.81)
L2 = (1.67, 19.39)
L4 = (1.5444, 55.82)
L5 = L6 = L7 = (1.661, 20.53)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.448, None),
    (3.341, 0.408, L1, -0.19752, -3.0641e-03, 8.3914e-05, -1.5386e-03, 1.0404e-03, -4.8568e-04, 1.3674e-04, -2.4043e-05, 2.4123e-06, -1.067e-07),
    (4.009, 0.333, None, -6.9397, 9.1391e-03, -2.9201e-03, -7.0451e-04, 6.0422e-04, -2.9427e-04, 8.0329e-05, -1.5069e-05, 1.9447e-06, -1.1315e-07),
    (7.562, 0.289, L2, 5.0837, -1.9564e-02, 3.2597e-03, -4.829e-03, 3.49e-03, -1.5047e-03, 3.9604e-04, -6.1271e-05, 5.0762e-06, -1.6464e-07),
    (5.512, 0.111, None, -44.731, 8.1841e-03, -1.2905e-02, 5.3488e-03, -1.5275e-03, 5.4477e-04, -2.5728e-04, 7.9824e-05, -1.2427e-05, 7.5285e-07),
    (5.781, 0.721, L3, -12.223, -9.8104e-03, 4.8912e-03, -5.7855e-03, 4.0599e-03, -1.4979e-03, 2.7073e-04, -1.5112e-05, -1.7004e-06, 1.9245e-07),
    (-14.851, 0.069, None, 39.176, -4.8593e-02, 3.7618e-02, -2.2399e-02, 1.0038e-02, -3.1853e-03, 6.8526e-04, -9.465e-05, 7.6541e-06, -2.7785e-07),
    (10.546, 0.344, L4, -61.119, -2.6379e-02, 2.9213e-02, -1.8299e-02, 8.199e-03, -2.8871e-03, 7.224e-04, -1.1631e-04, 1.0837e-05, -4.4389e-07),
    (16.825, 0.131, None, 6.4446, 1.5809e-02, -1.3314e-02, 5.3087e-03, -1.302e-03, -1.8654e-04, 2.0157e-04, -5.0364e-05, 5.6574e-06, -2.4522e-07),
    (10.382, 0.221, L5, 15.827, 1.4017e-04, -3.1071e-03, 1.5694e-04, 1.741e-03, -1.1155e-03, 3.4565e-04, -6.1149e-05, 5.9253e-06, -2.4631e-07),
    (6.829, 1.003, None, 6.469, -7.7856e-03, 1.9986e-03, -5.69e-04, 7.1345e-04, -2.6718e-04, 4.1358e-05, -2.6444e-06, 3.3697e-08, -8.2453e-10),
    (7.65, 0.344, L6, -33.626, -5.3288e-03, 6.9101e-04, -1.6891e-03, 9.6909e-04, -3.2031e-04, 6.5738e-05, -8.8158e-06, 7.2789e-07, -2.8457e-08),
    (6.54, 0.566, None, -49.868, 3.2931e-03, -4.3138e-03, 4.2606e-04, 2.4128e-04, -1.2051e-04, 2.6106e-05, -3.3065e-06, 2.4073e-07, -7.6749e-09),
    (5.636, 0.607, L7, -23.999, -3.1009e-04, 2.6051e-03, -2.2846e-03, 8.4087e-04, -2.0281e-04, 3.2221e-05, -3.2108e-06, 1.7787e-07, -4.099e-09),
    (5.15, 0.533, None, -28.776, 5.1948e-03, -2.8971e-03, 7.8345e-04, -2.1434e-04, 4.0261e-05, -4.7026e-06, 3.2599e-07, -1.2282e-08, 1.9401e-10),
    (7.226, 1.346, L8, -32.501, 9.2906e-03, -5.8419e-03, 1.0517e-03, -1.5893e-04, 1.7175e-05, -1.1123e-06, 4.0499e-08, -7.6376e-10, 5.8045e-12),
    (57.038, 0.303, None, -86.925, 2.0339e-02, -6.1255e-03, 7.8634e-04, -6.399e-05, 3.3928e-06, -1.1322e-07, 2.257e-09, -2.4359e-11, 1.0901e-13),
    (3.705, 0.601, L9, -16.939, -2.5917e-02, 3.0422e-03, -2.1513e-04, 1.0112e-05, -3.1339e-07, 6.2482e-09, -7.6526e-11, 5.2123e-13, -1.5055e-15),
    (1.958, 0.7, None, -5.8953, -1.9587e-02, 2.066e-03, -1.331e-04, 5.5666e-06, -1.5403e-07, 2.7513e-09, -2.9938e-11, 1.7851e-13, -4.4438e-16),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.767, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=7.827 / 1.95)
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
try:
    fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
    ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = float("nan")
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": height}
print(json.dumps(out))
