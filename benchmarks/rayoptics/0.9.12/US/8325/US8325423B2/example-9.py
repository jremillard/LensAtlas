"""US8325423B2/example-9: zoom lens, 11 elements, 6.05 to 18.74 mm, f/1.85 to 2.38. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.05, 1.85, 0.3, 21.11, 3.36, 4.53),
    2: (12.7, 2.18, 7.24, 5.99, 6.66, 6.06),
    3: (23.47, 2.56, 15.77, 1.08, 12.64, 4.73),
    4: (8.22, 1.97, 2.81, 13.46, 4.37, 5.22),
    5: (18.74, 2.38, 12.6, 2.06, 9.55, 6.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.25719e-05, -1.15184e-06, 1.25233e-08, -1.37009e-10),
    7: (0.0, -1.19585e-04, -1.40665e-06, 5.70135e-09, -5.5958e-11),
    11: (0.0, 5.20165e-06, -4.97308e-07, -2.78846e-09, 0.0),
    12: (0.0, 1.03347e-04, -6.4925e-07, 0.0, 0.0),
    19: (0.0, 3.3815e-05, -4.08974e-07, 9.72395e-10, 0.0),
    20: (0.0, -2.09352e-05, 5.82527e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.634, 1.0, (1.94595, 17.98)),  # 1
        (24.337, 3.7, (1.816, 46.62)),
        (169.931, d3, None),
        (71.4, 1.0, (1.883, 40.76)),
        (8.713, 4.86, None),  # 5
        (-49.021, 0.8, (1.58313, 59.38)),
        (13.893, 1.48, None),
        (22.967, 2.1, (2.00069, 25.46)),
        (-221.415, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (12.253, 2.1, (1.7432, 49.34)),
        (-277.973, 0.0, None),
        (0.0, 0.1, None),
        (8.188, 2.34, (1.64, 60.08)),
        (17.842, 0.7, (1.74, 28.3)),  # 15
        (6.012, 2.18, None),
        (-38.264, 0.7, (1.72825, 28.46)),
        (12.558, 2.56, (1.58313, 59.38)),
        (-12.311, d19, None),
        (11.747, 2.67, (1.497, 81.54)),  # 20
        (95.158, d21, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.97, None),  # 25
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
