"""US12422648B2/example-1: camera lens, 9 elements, 14.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 14.08 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.144, 1.5, (1.5168, 64.17)),  # 1
    (9.096, 5.171, None),
    (87.775, 1.7, (1.5365, 55.91)),
    (147.218, 0.15, None),
    (10.427, 2.66, (1.6397, 23.53)),  # 5
    (8.188, 1.852, None),
    (0.0, -0.056, None),  # 7: stop
    (30.043, 4.08, (1.768, 49.24)),
    (-18.334, 0.152, None),
    (14.562, 3.58, (1.5365, 55.91)),  # 10
    (-27.131, 0.15, None),
    (-148.371, 1.33, (1.6397, 23.53)),
    (10.908, 1.129, None),
    (33.914, 4.2, (1.5365, 55.91)),
    (-17.089, 1.648, None),  # 15
    (17.452, 2.1, (1.5365, 55.91)),
    (9.576, 0.683, None),
    (16.19, 2.02, (1.5365, 55.91)),
    (11.111, 1.0, None),
    (0.0, 1.1, (1.5168, 64.17)),  # 20
    (0.0, 2.241, None),
    (0.0, 1.1, (1.5168, 64.17)),
    (0.0, 0.01, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 6.96e-04, -1.45e-05, -7.19e-08, 2.41e-09, 0.0, 0.0),
    4: (0.0, 1.37e-03, -3.06e-05, -2.89e-07, 1.23e-08, 0.0, 0.0),
    5: (0.0, -2.86e-04, -1.83e-06, -4.46e-07, 1.39e-08, 0.0, 0.0),
    6: (0.0, -1.28e-03, 3.28e-05, -1.29e-06, 2.98e-08, 0.0, 0.0),
    8: (0.0, -2.55e-05, 2.05e-06, -3.2e-07, 9.13e-09, 0.0, 0.0),
    9: (0.0, 1.07e-04, -4.13e-06, 1.05e-08, 1.15e-09, 0.0, 0.0),
    10: (0.0, -8.78e-05, -5.47e-06, 1.02e-07, 1.43e-09, 0.0, 0.0),
    11: (0.0, -7.14e-04, 2.54e-05, -6.82e-07, 9.01e-09, 0.0, 0.0),
    12: (0.0, -5.18e-04, 2.55e-05, -7.99e-07, 7.74e-09, 0.0, 0.0),
    13: (0.0, -3.85e-04, 1.64e-05, -3.33e-07, 3.47e-10, 0.0, 0.0),
    14: (0.0, -2.56e-04, 7.64e-06, 3.44e-07, -7.15e-09, -1.73e-11, 0.0),
    15: (0.0, -4.43e-04, 2.37e-05, -3.95e-07, 7.38e-09, -7.36e-11, 0.0),
    16: (0.0, -1.65e-03, 2.27e-05, -8.49e-08, -5.31e-09, 6.12e-11, 0.0),
    17: (0.0, -1.76e-03, 2.01e-05, -1.67e-07, 4.64e-10, -3.97e-13, 0.0),
    18: (0.0, -1.92e-03, 4.09e-05, -4.03e-07, 1.91e-09, -4.52e-12, 5.99e-15),
    19: (0.0, -1.95e-03, 4.36e-05, -6.9e-07, 6.82e-09, -3.78e-11, 8.13e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
# From surface 19, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[18:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
