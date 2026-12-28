"""USRE46747E/embodiment-11: miniature camera lens, 5 elements, 2.2 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.2 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.88932, 0.372, (1.544, 55.9)),  # 1
    (9.5637, 0.015, None),
    (0.0, 0.064, None),  # 3: stop
    (76.3838, 0.23, (1.65, 21.4)),
    (2.47421, 0.111, None),  # 5
    (1.87298, 0.232, (1.544, 55.9)),
    (2.48922, 0.242, None),
    (-2.25845, 0.283, (1.65, 21.4)),
    (-4.8542, 0.03, None),
    (0.84625, 0.469, (1.535, 56.3)),  # 10
    (0.68937, 0.3, None),
    (0.0, 0.1, (1.516, 64.1)),
    (0.0, 0.136, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.448548, -5.85059e-02, -1.42851e-01, -1.21959e+00, -1.23231e+00, -2.54808e+00, 6.59331e-01, 0.0),
    2: (-894.672, -4.26459e-01, 5.02376e-01, -2.34036e+00, 3.86129e+00, -4.24481e-01, -1.61828e-01, 0.0),
    4: (0.0, -3.11702e-01, 2.58544e+00, -1.27936e+00, -6.54714e-01, -4.21842e-01, 2.70837e-01, 0.0),
    5: (-7.9529, -1.49839e-01, 2.70971e+00, -3.42914e-01, 1.97696e+00, -1.72993e-01, 1.92078e-01, 0.0),
    6: (-27.4951, -3.80038e-01, -2.10773e-01, 3.40313e-01, -3.19399e+00, -3.03682e+00, 5.86777e+00, -3.70004e+00),
    7: (-21.0141, -1.49837e-01, -4.63623e-01, 8.18347e-01, -7.14987e-01, -7.60853e-02, -6.63676e-01, 0.0),
    8: (-252.088, 1.89162e-01, -1.37577e+00, 1.51214e+00, -1.55392e+00, 9.52445e-02, 3.07718e-01, 1.02469e+00),
    9: (-1.64555, 2.50407e-01, -6.1599e-01, 7.90312e-02, 3.76885e-01, -9.78978e-02, -3.09399e-01, 1.92688e-01),
    10: (-16.4652, -3.60422e-01, 2.1673e-01, -5.17629e-02, 2.74577e-03, 8.79829e-04, -1.82048e-03, 9.96584e-04),
    11: (-8.24454, -1.78572e-01, 8.25622e-02, -4.49105e-02, 9.02979e-03, -2.94899e-03, 1.03242e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
