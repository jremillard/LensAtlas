"""US10018811B2/example-2: camera lens, 13 elements, 16.48 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 16.48 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.1597, 2.4333, (1.80518, 25.42)),  # 1
    (17.4979, 5.0163, None),
    (41.2286, 1.8, (1.58313, 59.38)),
    (18.5501, 9.2712, None),
    (-38.7431, 1.3, (1.603, 65.44)),  # 5
    (56.1485, 0.4295, None),
    (73.2421, 7.468, (2.001, 29.13)),
    (-43.0083, 1.389, None),
    (-28.2782, 1.992, (1.7725, 49.6)),
    (-50.9966, 0.13, None),  # 10
    (36.6393, 4.9872, (1.883, 40.76)),
    (-156.2709, 5.9172, None),
    (19.5658, 3.9585, (1.816, 46.62)),
    (153.9081, 0.155, None),
    (50.688, 1.1157, (1.95906, 17.47)),  # 15
    (16.3444, 4.3298, None),
    (0.0, 3.3231, None),  # 17: stop
    (-16.2217, 1.6, (1.68893, 31.08)),
    (-68.9717, 0.1, None),
    (62.4614, 5.1599, (1.59282, 68.62)),  # 20
    (-14.7097, 1.3, (1.51742, 52.43)),
    (-21.1072, 0.13, None),
    (-44.9529, 2.1373, (1.59282, 68.62)),
    (-24.2268, 1.5513, None),
    (-235.2125, 2.1185, (1.7725, 49.6)),  # 25
    (-54.268, 11.8, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 4.767, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (3.9367001, 1.7600984e-05, 1.2153834e-05, 1.1346506e-05, -1.2961465e-06, -5.2491531e-08, 1.2890037e-08, -5.1270877e-10, 7.2682435e-11, -1.6921003e-11, 1.8253279e-12, -1.3548607e-13, 7.2486407e-15, -1.5983597e-16, 5.824512e-18, -2.1004499e-18, 1.9588723e-19, -7.3492797e-21, 1.0160485e-22),
    4: (-0.11108613, -1.4960903e-05, 3.36941e-05, 4.3109039e-06, 1.5838869e-08, -1.3390289e-07, -3.8301951e-09, 2.9600322e-09, -1.6644945e-10, -5.299077e-12, -1.1572305e-13, 9.2926253e-14, -1.4620957e-15, -4.3370282e-16, 1.4405577e-17, 1.7975874e-18, -1.7987334e-19, 6.7003261e-21, -9.5217456e-23),
    18: (-0.967185091, -4.3044569e-06, 1.3482063e-05, -4.9055349e-06, 6.7727293e-07, -1.4550044e-07, -4.9898682e-09, -4.1091887e-09, 1.1341131e-09, 2.8953124e-10, -4.929297e-11, -5.9749304e-12, 3.0935063e-13, 1.9718966e-13, -6.201739e-15, -2.5786198e-15, 1.0036902e-16, 1.5002724e-17, -8.4601376e-19),
    19: (-5.9716305, -4.865979e-06, 1.1129246e-04, -6.6031513e-06, 2.0912998e-06, -5.7238633e-07, 4.7721542e-08, 1.0973671e-09, 4.8202925e-10, -1.3659866e-10, 1.4266441e-11, -3.5351373e-12, 2.8150077e-13, 3.6731264e-14, -1.3833792e-15, -7.032938e-16, 3.4999802e-17, 3.2914102e-18, -2.069456e-19),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
