"""US11112580B2/embodiment-1: miniature camera lens, 8 elements, 6.68 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.68 / 1.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.972, None),  # 1: stop
    (2.857, 1.358, (1.545, 56)),
    (16.18, 0.044, None),
    (12.935, 0.32, (1.676, 19)),
    (5.415, 0.41, None),  # 5
    (0.0, 0.054, None),
    (6.015, 0.35, (1.686, 18.4)),
    (6.111, 0.158, None),
    (0.0, 0.082, None),
    (-73.239, 0.576, (1.544, 55.9)),  # 10
    (-9.676, 0.135, None),
    (-18.022, 0.418, (1.544, 55.9)),
    (-24.703, 0.526, None),
    (36.414, 0.474, (1.56, 44.2)),
    (5.178, 0.087, None),  # 15
    (2.12, 0.559, (1.544, 55.9)),
    (6.034, -0.867, None),
    (0.0, 1.92, None),
    (-6.413, 0.542, (1.544, 55.9)),
    (5.61, 0.45, None),  # 20
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0070804, -1.8828e-03, 2.3955e-03, -1.5829e-03, 6.3492e-04, -1.5538e-04, 2.1916e-05, -1.4638e-06, 0.0, 0.0),
    3: (-23.366, -1.6584e-02, 1.4743e-02, -6.2555e-03, 1.393e-03, -1.494e-04, 5.1911e-06, 0.0, 0.0, 0.0),
    4: (9.1085, -1.946e-02, 1.496e-02, -5.1034e-03, 8.1859e-04, -1.7731e-05, -3.6368e-06, 0.0, 0.0, 0.0),
    5: (-0.17123, -7.1983e-03, 6.8045e-03, -4.2131e-03, 2.2954e-03, -7.0593e-04, 9.5363e-05, 0.0, 0.0, 0.0),
    7: (5.6658, -2.4146e-02, -8.1392e-03, 6.8059e-03, -4.7232e-03, 1.4466e-03, -1.4845e-04, 0.0, 0.0, 0.0),
    8: (5.5951, -1.188e-02, -2.0365e-02, 1.8889e-02, -1.08e-02, 3.0147e-03, -3.2572e-04, 5.5921e-06, 0.0, 0.0),
    10: (0.0, 1.6692e-02, -3.7954e-02, 3.8152e-02, -2.0626e-02, 5.839e-03, -8.0538e-04, 4.2796e-05, 0.0, 0.0),
    11: (0.36026, 6.5801e-02, -9.8487e-02, 7.0499e-02, -2.8884e-02, 6.6963e-03, -8.1899e-04, 4.1501e-05, 0.0, 0.0),
    12: (30.793, 8.9064e-02, -1.1563e-01, 6.9774e-02, -2.394e-02, 4.3469e-03, -3.5127e-04, 6.9412e-06, 0.0, 0.0),
    13: (50.575, 3.4936e-02, -4.0622e-02, 1.4252e-02, -8.9772e-04, -1.0389e-03, 3.429e-04, -4.1572e-05, 1.7845e-06, 0.0),
    14: (0.0, 3.1776e-02, -3.0134e-02, 1.3807e-02, -4.6698e-03, 1.0074e-03, -1.3573e-04, 1.0322e-05, -3.2692e-07, 0.0),
    15: (-31.755, -3.964e-02, 1.0315e-02, -3.0035e-03, 6.0133e-04, -1.2688e-04, 2.5559e-05, -3.0513e-06, 1.7809e-07, -3.9553e-09),
    16: (-1.0, -6.7105e-02, 2.0331e-02, -1.0274e-02, 2.8122e-03, -4.3062e-04, 3.9118e-05, -2.1041e-06, 6.2865e-08, -8.3078e-10),
    17: (0.0, 2.8365e-02, -1.9991e-02, 3.2189e-03, 3.0935e-05, -9.4739e-05, 1.6151e-05, -1.3112e-06, 5.3683e-08, -8.8687e-10),
    19: (0.0, -4.7231e-02, 1.0987e-02, -1.678e-03, 2.2118e-04, -2.1749e-05, 1.4118e-06, -5.6333e-08, 1.2492e-09, -1.1779e-11),
    20: (-0.67889, -4.7218e-02, 1.0481e-02, -1.9075e-03, 2.3983e-04, -1.8914e-05, 8.8448e-07, -2.2649e-08, 2.6144e-10, -6.0119e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 19}  # number: front surface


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
