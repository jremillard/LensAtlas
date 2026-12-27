"""US10437016B2/example-1: camera lens, 9 elements, 12.01 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 12.01 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.83562, 1.0, (1.90366, 31.31)),  # 1
    (6.99091, 3.182, None),
    (61.98746, 1.645, (1.53391, 55.87)),
    (14.43584, 3.022, None),
    (18.42163, 10.0, (1.834, 37.16)),  # 5
    (-13.22022, 1.566, (1.51742, 52.43)),
    (29.82262, 3.935, None),
    (0.0, 0.5, None),  # 8: stop
    (10.16723, 3.847, (1.7725, 49.6)),
    (-225.33523, 0.1, None),  # 10
    (-376.41576, 1.0, (1.80518, 25.42)),
    (12.54542, 1.039, None),
    (0.0, 5.752, (1.618, 63.33)),
    (-6.19663, 1.83, (1.8, 29.84)),
    (-12.78905, 0.234, None),  # 15
    (13.49042, 2.364, (1.53391, 55.87)),
    (17.26842, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.06, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 6.9388939e-19, 3.4810087e-04, 8.1741868e-05, 5.2900992e-05, -2.9760433e-05, -1.3440509e-07, 1.9541905e-06, -1.4468915e-07, -6.0130002e-08, 6.0633586e-09, 1.0428727e-09, -1.099245e-10, -1.0436296e-11, 1.0129092e-12, 5.6214703e-14, -4.5724991e-15, -1.2619718e-16, 7.8042185e-18),
    4: (0.0, 0.0, -5.9275763e-04, 1.0757143e-03, -3.9103308e-04, 1.5842551e-05, 2.551789e-05, -5.3992076e-06, -4.1212356e-07, 2.3443076e-07, -7.8401978e-09, -4.8035027e-09, 3.9356177e-10, 5.2706647e-11, -6.0304373e-12, -2.9943536e-13, 4.2050227e-14, 6.9331013e-16, -1.1309025e-16),
    16: (0.0, 2.0383001e-18, -1.1310106e-03, 4.9024198e-04, -1.1083102e-04, -3.6126998e-05, 1.3683629e-05, 1.1810234e-06, -7.2957209e-07, -2.2137803e-08, 2.1501033e-08, 2.4538411e-10, -3.702159e-10, -1.5591446e-12, 3.7000591e-12, 5.0635543e-15, -1.9871592e-14, -6.0048612e-18, 4.4334504e-17),
    17: (0.0, 6.9388939e-19, -6.3914091e-04, 1.545773e-05, 6.8293275e-05, -4.5677841e-05, 3.8084317e-06, 2.7991788e-06, -4.7132806e-07, -8.2712995e-08, 1.7717389e-08, 1.3882993e-09, -3.3508292e-10, -1.3484271e-11, 3.4525756e-12, 7.0663743e-14, -1.8507095e-14, -1.547395e-16, 4.0461628e-17),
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
