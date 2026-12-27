"""US8416505B2/example-5: zoom lens, 11 elements, 4.39 to 91.52 mm, f/2.95 to 6.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21
    1: (4.39, 2.95, 0.46, 14.4, 3.57, 0.49, 1.42),
    2: (12.18, 4.53, 7.66, 8.24, 3.88, 6.15, 1.58),
    3: (91.52, 6.83, 22.02, 0.54, 3.99, 13.53, 0.64),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -8.34408e-04, -2.05634e-05, -2.11872e-06),
    14: (0.0, 1.00116e-04, -2.12976e-05, -2.06386e-06),
    21: (0.0, 1.40798e-03, -2.0658e-05, 5.5819e-07),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.671, 0.83, (1.801, 34.97)),  # 1
        (17.55, 3.0, (1.497, 81.54)),
        (160.357, 0.15, None),
        (19.52, 2.23, (1.497, 81.54)),
        (118.212, d5, None),  # 5
        (-177.924, 0.4, (1.883, 40.76)),
        (5.95, 2.46, None),
        (-16.543, 0.4, (1.72916, 54.68)),
        (15.575, 0.2, None),
        (11.548, 1.13, (1.94595, 17.98)),  # 10
        (79.158, d11, None),
        (0.0, 0.66, None),  # 12: stop
        (5.486, 2.84, (1.58313, 59.38)),
        (-39.378, 0.63, None),
        (15.425, 0.4, (1.90366, 31.31)),  # 15
        (4.19, 3.13, (1.51633, 64.14)),
        (-8.177, d17, None),
        (-4.463, 0.4, (1.51633, 64.14)),
        (18.084, d19, None),
        (38.07, 3.07, (1.53071, 55.6)),  # 20
        (-6.331, d21, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.51, None),  # 25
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
