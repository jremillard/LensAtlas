"""US9201216B2/embodiment-3: miniature camera lens, 6 elements, 3.27 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.27 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.152, 0.209, (1.572, 56)),  # 1
    (1.856, 0.281, None),
    (0.0, -0.16, None),  # 3: stop
    (1.452, 0.409, (1.572, 56)),
    (9.347, 0.05, None),  # 5
    (3.497, 0.24, (1.639, 23.5)),
    (2.023, 0.268, None),
    (14.953, 0.343, (1.572, 56)),
    (-18.904, 0.346, None),
    (-19.928, 0.331, (1.639, 23.5)),  # 10
    (28.794, 0.289, None),
    (1.298, 0.753, (1.572, 56)),
    (1.235, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.304, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.7292, -8.1254e-02, 2.7219e-02, -8.4889e-02, 9.6244e-02, -4.9565e-02, 1.1378e-02, 0.0),
    2: (-9.9551, -1.6583e-01, -1.0793e-02, 7.8378e-02, -1.3394e-02, -3.6561e-02, 2.047e-02, 0.0),
    4: (-5.0357, 6.4047e-02, -5.6911e-02, -2.6696e-02, 1.1972e-01, -9.3354e-02, 2.4259e-02, 0.0),
    5: (-13.728, -5.3279e-02, 9.7348e-02, -3.0086e-01, -2.7441e-02, 6.2678e-01, -3.5996e-01, 0.0),
    6: (-14.498, -1.3309e-01, 2.1723e-01, -3.2578e-01, -8.7e-02, 7.2863e-01, -4.1022e-01, 0.0),
    7: (-2.9779, -6.7139e-02, 2.3577e-01, -4.5202e-01, 6.1902e-01, -5.1298e-01, 1.9546e-01, 0.0),
    8: (2.8389, -6.9742e-02, 4.8713e-03, 8.5464e-02, -1.3054e-01, 7.9621e-02, 9.1185e-02, -9.7056e-02),
    9: (-20.0, -5.1967e-02, -1.6778e-01, 3.294e-01, -4.2136e-01, 2.9004e-01, -5.3573e-02, 0.0),
    10: (5.0, 1.6131e-02, -2.0282e-01, 5.8772e-01, -1.4957e+00, 1.9048e+00, -1.2511e+00, 3.2724e-01),
    11: (-20.0, -2.8769e-01, 6.1536e-01, -8.9972e-01, 7.7875e-01, -4.1674e-01, 1.2505e-01, -1.565e-02),
    12: (-7.5428, -1.3168e-01, 4.7565e-02, -9.8489e-03, 6.7892e-04, 1.8011e-04, -3.9509e-05, 2.2158e-06),
    13: (-4.4514, -7.1558e-02, 2.2757e-02, -5.3898e-03, 7.6087e-04, -7.3262e-05, 3.6035e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
