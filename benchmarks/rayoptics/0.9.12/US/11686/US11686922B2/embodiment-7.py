"""US11686922B2/embodiment-7: wide-angle lens, 7 elements, 3.79 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.79 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.383, 0.674, (1.559, 40.4)),  # 1
    (99.613, 0.03, None),
    (1.466, 0.27, (1.614, 26)),
    (1.346, 0.449, None),
    (0.0, 0.136, None),  # 5: stop
    (9.035, 0.838, (1.544, 56)),
    (-2.484, -0.178, None),
    (0.0, 0.718, None),
    (-3.169, 0.336, (1.656, 21.3)),
    (-9.605, 0.24, None),  # 10
    (-2.343, 1.086, (1.544, 56)),
    (-0.897, 0.056, None),
    (2.116, 0.513, (1.578, 35.2)),
    (0.816, 0.614, None),
    (14.497, 0.379, (1.603, 28.5)),  # 15
    (40.184, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (4.3577, 6.1437e-02, -2.9206e-02, 1.3768e-02, -4.5187e-03, 9.702e-04, -1.2011e-04, 6.2388e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 7.726e-02, -7.5666e-02, 5.9442e-02, -3.3206e-02, 1.2345e-02, -2.9132e-03, 3.9448e-04, -2.3272e-05, 0.0, 0.0, 0.0),
    3: (-3.9941, 4.0427e-02, -8.4811e-02, -5.8015e-03, 4.5172e-02, -2.0306e-02, 2.8124e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-2.3145, -3.8045e-02, 1.062e-01, -3.2961e-01, 5.1023e-01, -3.8687e-01, 1.3508e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (32.024, -1.4142e-02, -8.3689e-03, -1.8908e-02, 3.746e-02, -4.7986e-02, 2.0353e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.3977, -3.6988e-02, -3.8375e-02, 1.0463e-01, -1.7707e-01, 1.61e-01, -7.8062e-02, 1.5198e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.4196e-01, -2.2065e-02, 1.4294e-02, 5.9069e-02, -6.5441e-02, 3.4746e-02, -9.363e-03, 9.7656e-04, 0.0, 0.0, 0.0),
    10: (0.0, -5.2663e-02, -5.4885e-02, 1.0446e-02, 8.1493e-02, -9.3734e-02, 5.006e-02, -1.4739e-02, 2.3333e-03, -1.5716e-04, 0.0, 0.0),
    11: (-1.0224, 7.8731e-02, -8.1028e-02, -4.8801e-02, 1.71e-01, -1.5355e-01, 7.1832e-02, -1.9144e-02, 2.7609e-03, -1.6744e-04, 0.0, 0.0),
    12: (-4.0885, -1.7383e-01, 1.7039e-01, -1.4829e-01, 8.9937e-02, -3.3408e-02, 7.6258e-03, -1.0574e-03, 8.2249e-05, -2.7612e-06, 0.0, 0.0),
    13: (-3.4013, -9.746e-02, 5.0808e-02, -1.8318e-02, 4.4282e-03, -7.1565e-04, 7.5914e-05, -5.0496e-06, 1.9031e-07, -3.0915e-09, 0.0, 0.0),
    14: (-4.2578, -3.9395e-02, 2.3426e-02, -1.0613e-02, 3.3598e-03, -7.5579e-04, 1.2039e-04, -1.337e-05, 1.0032e-06, -4.8099e-08, 1.3231e-09, -1.5827e-11),
    15: (-37.032, 6.4621e-02, -4.094e-02, 1.4774e-02, -3.6957e-03, 6.4703e-04, -7.8888e-05, 6.6137e-06, -3.7182e-07, 1.3344e-08, -2.7565e-10, 2.4899e-12),
    16: (-44.911, 6.3596e-02, -3.8011e-02, 1.1919e-02, -2.4637e-03, 3.4991e-04, -3.4291e-05, 2.3004e-06, -1.0341e-07, 2.9729e-09, -4.9351e-11, 3.5959e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
