"""US10054791B2/example-9: wide-angle lens, 6 elements, 3.33 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.33 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.3736, 1.01, (1.58313, 59.38)),  # 1
    (3.3285, 2.445, None),
    (-14.597, 1.932, (1.8061, 40.93)),
    (-9.9257, 1.59, None),
    (0.0, 0.25, None),  # 5: stop
    (9.4702, 0.8, (1.92286, 18.9)),
    (7.1652, 2.165, None),
    (8.8618, 2.385, (1.603, 65.44)),
    (-6.9866, 0.155, None),
    (7.0553, 3.556, (1.58913, 61.13)),  # 10
    (-5.4694, 0.529, None),
    (-4.2952, 0.8, (1.92286, 18.9)),
    (-25.5142, 3.2368, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0334431, -5.8024774e-05, 1.6955864e-06, 1.043149e-07, 2.5067838e-10, -3.8448124e-11, -2.2859516e-12),
    2: (-0.01969923, -2.8189727e-04, 2.1923972e-05, -2.7590165e-06, -1.053054e-06, -2.4352323e-08, 1.2838233e-08),
    3: (3.9803975, -2.4592151e-05, -1.4721083e-04, 3.345736e-05, -2.52162e-06, -4.7567233e-08, 2.0615387e-08),
    4: (-3.9122859, -1.354115e-04, 3.5104654e-05, 7.3374649e-06, -2.1893681e-06, 1.9800451e-07, 2.1789265e-08),
    8: (-3.3566731, 3.4500517e-04, -9.7141907e-05, -2.5227471e-06, -1.5434752e-06, 1.2915844e-08, -1.6042183e-08),
    9: (-1.066641328, -1.0417181e-04, -5.3439221e-05, 1.1083583e-07, -8.0806789e-07, 1.5164494e-09, -1.053533e-09),
    10: (-0.58945892, -4.2399135e-05, -4.4417478e-06, 7.917889e-07, 2.0223586e-08, 2.4212796e-08, -5.6950966e-09),
    11: (-0.03124535, 1.7945446e-05, 1.3280435e-05, 6.4981907e-07, -4.0474813e-08, 5.900376e-09, -5.4939693e-09),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
