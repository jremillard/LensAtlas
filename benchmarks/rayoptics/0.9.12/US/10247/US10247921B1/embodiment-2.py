"""US10247921B1/embodiment-2: miniature camera lens, 7 elements, 3.777 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.777 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.15, None),  # 1: stop
    (46.9006, 0.229, (1.8052, 25.46)),
    (18.374, 0.101, None),
    (3.43, 0.554, (1.5445, 55.99)),
    (-3.3945, 0.027, None),  # 5
    (5.0776, 0.264, (1.6713, 19.24)),
    (3.2336, 0.648, None),
    (15.4983, 0.283, (1.6713, 19.24)),
    (5.8825, 0.18, None),
    (-5.5787, 0.945, (1.5352, 56.09)),  # 10
    (-0.8292, 0.069, None),
    (-0.6466, 0.18, (1.5352, 56.09)),
    (-11.2356, 0.03, None),
    (0.703, 0.65, (1.5352, 56.09)),
    (0.8496, 0.646, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-99.053, -1.1039e-01, 4.5333e-02, 6.2806e-03, -5.748e-02, 1.3197e-01, -8.9024e-02, 1.1634e-02),
    3: (52.52, -1.6427e-01, 1.4439e-01, -2.103e-01, 4.6304e-01, -5.5061e-01, 3.72e-01, -1.1331e-01),
    4: (-8.2855, -4.7654e-02, -1.2945e-02, 2.3013e-02, 4.7405e-03, -1.1928e-02, 1.7368e-02, -1.6323e-02),
    5: (-22.615, -5.5951e-02, -2.0492e-01, 3.9922e-01, -4.024e-01, 2.2611e-01, -6.4295e-02, 1.8439e-03),
    6: (0.0, -8.8045e-02, -1.5169e-01, 4.3074e-01, -4.7218e-01, 3.4283e-01, -1.7788e-01, 4.3454e-02),
    7: (0.0, -1.3998e-01, 3.604e-02, 2.6835e-02, -3.7374e-02, 5.8172e-02, -5.5552e-02, 1.6446e-02),
    8: (96.425, -1.4948e-01, -2.921e-04, -3.2733e-02, 2.9227e-02, 3.2244e-02, -2.4635e-02, 2.6625e-03),
    9: (13.777, -1.1842e-01, 3.6667e-03, 3.0073e-03, 3.3462e-03, 3.4485e-03, -8.7618e-04, -4.0308e-04),
    10: (12.301, -3.2527e-02, 2.1713e-02, -7.867e-03, 1.5778e-03, 2.1962e-03, 2.9509e-04, -2.7354e-04),
    11: (-2.8601, -7.6851e-02, 1.5535e-02, -1.5842e-03, 5.1294e-04, 1.8614e-04, 1.2766e-04, 3.0606e-05),
    12: (-8.7683, -2.1461e-02, -2.8899e-03, -1.8218e-03, -2.0231e-04, -5.0047e-05, -3.5295e-06, 1.9881e-05),
    13: (29.248, -9.4963e-03, -3.0529e-03, -3.6129e-04, 7.6542e-06, 2.0212e-05, 6.5955e-06, 4.3425e-07),
    14: (-8.9901, -4.5849e-02, 8.0712e-06, 8.1464e-04, 4.3933e-06, -1.0486e-05, -7.6969e-09, 8.7931e-08),
    15: (-4.0692, -3.3358e-02, 4.692e-03, -4.5322e-04, 1.747e-05, 5.6659e-07, -1.8235e-07, 1.2229e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
