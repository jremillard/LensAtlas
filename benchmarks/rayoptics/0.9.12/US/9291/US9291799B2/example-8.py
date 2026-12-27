"""US9291799B2/example-8: zoom lens, 9 elements, 3.49 to 9.94 mm, f/2.44 to 4.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.49, 2.44, 7.32, 2.01, 1.1),
    2: (5.82, 3.45, 4.26, 0.9, 5.28),
    3: (9.94, 4.71, 0.75, 2.1, 7.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.22684e-04, -2.52912e-05, 0.0, 0.0),
    2: (-0.485, 1.90053e-04, 7.4267e-05, -7.20348e-06, 0.0),
    8: (-3.162, 4.0446e-03, -2.22388e-04, 7.89689e-06, 3.8689e-07),
    9: (3.735, -1.28763e-04, 7.27635e-05, -1.62107e-05, 1.77773e-06),
    13: (0.0, -8.54796e-04, 4.44393e-04, 0.0, 0.0),
    14: (-5.0, 2.27778e-04, 3.99119e-04, 0.0, 0.0),
    15: (0.0, 2.21189e-03, 3.4419e-04, 0.0, 0.0),
    16: (0.0, 6.13826e-03, 8.04562e-04, 0.0, 0.0),
    17: (0.0, 7.6097e-03, 1.11618e-03, 0.0, 0.0),
    18: (0.0, 1.64654e-03, 1.97227e-04, 1.54732e-05, 0.0),
    19: (0.0, -1.04944e-05, -1e-04, 1.85791e-05, 0.0),
    20: (0.0, 5e-04, 1e-04, 9.70322e-06, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-200.0, 0.4, (1.7432, 49.29)),  # 1
        (3.692, 1.2, None),
        (0.0, 4.7, (1.883, 40.8)),
        (0.0, 0.35, None),
        (8.924, 0.65, (1.94595, 17.98)),  # 5
        (12.689, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (4.059, 1.47, (1.4971, 81.56)),
        (-28.249, 0.5, None),
        (3.991, 1.19, (1.497, 81.54)),  # 10
        (7.566, 0.4, (2.001, 29.13)),
        (3.0, 0.37, None),
        (5.917, 1.15, (1.53367, 55.82)),
        (-10.389, d14, None),
        (-10.841, 0.76, (1.53367, 55.82)),  # 15
        (-3.448, 0.31, None),
        (-2.956, 0.4, (1.53367, 55.82)),
        (33.329, d18, None),
        (8.884, 0.9, (1.53367, 55.82)),
        (-21.805, 0.3, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.7, None),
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
