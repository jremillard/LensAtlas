"""US10353176B2/embodiment-9: wide-angle lens, 6 elements, 2.03 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.03 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.076, None),  # 1: stop
    (-4.525, 0.318, (1.544, 55.9)),
    (-2.518, 0.057, None),
    (10.602, 0.363, (1.544, 55.9)),
    (-2.398, -0.142, None),  # 5
    (0.0, 0.172, None),
    (4.234, 0.21, (1.634, 23.8)),
    (2.224, 0.2, None),
    (-2.417, 0.811, (1.544, 55.9)),
    (-0.747, 0.029, None),  # 10
    (-3.646, 0.3, (1.66, 20.4)),
    (12.778, 0.03, None),
    (0.75, 0.35, (1.544, 55.9)),
    (0.516, 0.55, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0000000017882, -3.3839e-01, -3.8493e-01, 1.6883e+00, -8.1062e+00, 0.0, 0.0, 0.0),
    3: (-67.961, -1.5039e+00, 2.8406e+00, -6.7216e+00, 1.1564e+01, -1.8387e+01, 0.0, 0.0),
    4: (-70.655, -7.7141e-01, 3.6729e-02, 7.6569e+00, -6.2213e+01, 1.8856e+02, -2.3939e+02, 0.0),
    5: (-1.1572, -3.8641e-01, 1.2828e+00, -8.4264e+00, 1.9705e+01, -2.2766e+01, 8.7325e+00, 0.0),
    7: (-77.49, -6.4566e-01, 1.2122e+00, -5.2637e+00, 9.8294e+00, -6.9045e+00, 1.5475e+00, 0.0),
    8: (-19.666, -2.1924e-01, -1.0522e-02, -2.6821e-01, 7.4509e-01, -5.91e-01, 1.3986e-01, 0.0),
    9: (-13.49, -1.3706e-01, 4.2085e-01, -1.4044e+00, 2.5396e+00, -2.1776e+00, 8.5625e-01, -1.241e-01),
    10: (-2.0312, -1.254e-01, 1.8432e-04, 8.2769e-02, -4.4507e-01, 6.7498e-01, -3.5335e-01, 6.0084e-02),
    11: (-1.0, 4.3614e-01, -6.0225e-01, 4.118e-01, -1.4726e-01, 1.8712e-02, 2.5679e-04, -6.6298e-05),
    12: (-1.0, 3.4845e-01, -5.4049e-01, 4.1122e-01, -1.8678e-01, 4.962e-02, -6.99e-03, 3.9621e-04),
    13: (-2.5565, -2.6086e-01, 1.3477e-01, -1.1723e-01, 7.0546e-02, -2.0916e-02, 2.9608e-03, -1.6187e-04),
    14: (-2.5487, -2.0122e-01, 1.1089e-01, -5.2516e-02, 1.7929e-02, -3.9977e-03, 4.9635e-04, -2.5027e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
