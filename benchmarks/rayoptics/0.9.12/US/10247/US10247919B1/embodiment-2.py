"""US10247919B1/embodiment-2: miniature camera lens, 7 elements, 3.81 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.81 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # 1: stop
    (42.406, 0.278, (1.6713, 19.24)),
    (15.9018, 0.089, None),
    (2.9781, 0.759, (1.8042, 46.5)),
    (-10.4686, 0.03, None),  # 5
    (5.5801, 0.21, (1.6713, 19.24)),
    (3.3457, 0.618, None),
    (8.4921, 0.333, (1.6713, 19.24)),
    (3.7452, 0.13, None),
    (-8.6752, 0.696, (1.5352, 56.09)),  # 10
    (-1.2759, 0.02, None),
    (-4.0169, 0.385, (1.5352, 56.09)),
    (25.9214, 0.02, None),
    (4.5949, 0.851, (1.8042, 46.5)),
    (1.8149, 0.327, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-99.008, -7.1988e-02, 9.5404e-03, 7.4091e-02, -1.909e-01, 2.9477e-01, -2.4833e-01, 8.1789e-02),
    3: (99.067, -9.6991e-02, 1.0515e-01, -1.9485e-01, 4.6526e-01, -6.3231e-01, 4.0238e-01, -1.0134e-01),
    4: (-12.803, 4.3594e-02, -6.0769e-03, -1.155e-02, 4.0391e-02, -3.3605e-02, -2.3229e-02, 1.3646e-02),
    5: (-51.582, -3.3525e-02, -1.7888e-01, 4.903e-01, -4.6167e-01, 1.7837e-01, -1.0917e-01, 6.2685e-02),
    6: (0.0, -7.646e-02, -2.5225e-01, 6.2021e-01, -4.3884e-01, 1.5933e-01, -2.7837e-01, 1.8513e-01),
    7: (0.0, -5.6446e-02, -8.1952e-02, 1.069e-01, 1.2221e-02, 8.5837e-04, -1.5339e-01, 9.9841e-02),
    8: (54.566, -1.2805e-01, -1.7849e-02, -3.3871e-02, 2.7557e-02, 2.213e-02, -3.8611e-02, 8.4158e-03),
    9: (5.6505, -1.2504e-01, 7.7459e-03, 1.5136e-03, -6.1195e-05, 1.8963e-03, -9.3684e-04, 8.477e-05),
    10: (2.9598, 8.7702e-03, 2.2937e-02, -8.7814e-03, -1.9913e-04, 8.6557e-04, -8.1006e-07, -8.3641e-05),
    11: (-3.9575, -5.0241e-02, 3.2528e-02, -5.6721e-04, -3.8962e-04, -8.2668e-05, -1.3663e-05, 1.0391e-05),
    12: (-60.366, -6.5374e-02, 2.6146e-04, 6.2144e-04, 1.3169e-04, 1.7598e-04, 4.9469e-05, 7.7432e-06),
    13: (88.609, -2.486e-03, -1.7597e-04, -4.9409e-05, 3.4184e-06, 1.1431e-06, 5.2744e-08, 6.2737e-09),
    14: (-92.572, -1.306e-03, -5.0802e-04, 5.2791e-05, 1.0426e-05, 1.181e-07, -1.2405e-07, -3.1423e-09),
    15: (-13.872, -2.1131e-02, 2.8301e-03, -2.4753e-04, -1.9216e-06, 9.866e-07, 1.9066e-07, -2.1357e-08),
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
