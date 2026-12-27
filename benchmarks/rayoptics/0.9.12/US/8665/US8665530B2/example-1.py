"""US8665530B2/example-1: zoom lens, 10 elements, 6.29 to 13.84 mm, f/3.54 to 4.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d12, d15, d19, d21, d26
    1: (6.29, 3.54, 0.4, 5.68, 3.64, 3.39, 2.24, 0.963427),
    2: (10.64, 4.21, 2.88, 3.21, 1.87, 3.25, 4.16, 0.911893),
    3: (18.0, 4.52, 5.68, 0.4, 1.0, 2.89, 5.39, 0.912315),
    4: (8.18, 3.84, 1.71, 4.37, 2.82, 3.37, 3.07, 0.957769),
    5: (13.84, 4.5, 4.13, 1.95, 1.12, 3.14, 5.02, 0.905748),
}

ASPHERES = {  # surface: K, A4, A6
    6: (-0.774, -6.99084e-05, -1.63964e-06),
    7: (-0.604, 1.85716e-05, -1.06515e-06),
    13: (-1.175, 3.4507e-05, -1.393e-05),
    16: (-2.714, 1.15704e-03, -2.57943e-06),
    17: (0.0, 1.77061e-03, -1.33371e-05),
    22: (-5.0, -1.33394e-04, 1.40162e-05),
    23: (0.0, -1.06788e-03, 2.28369e-05),
}  # fmt: skip


def rows(d7, d12, d15, d19, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (241.92, 0.7, (1.94595, 17.98)),
        (11.157, 1.2, None),
        (0.0, 7.4, (1.90366, 31.32)),
        (0.0, 0.2, None),  # 5
        (11.463, 1.74, (1.8061, 40.88)),
        (-18.11, d7, None),
        (-23.345, 0.5, (1.883, 40.76)),
        (11.119, 0.56, None),
        (-22.303, 0.5, (1.80041, 46.56)),  # 10
        (8.361, 1.17, (1.92286, 18.9)),
        (52.372, d12, None),
        (8.409, 0.97, (1.53367, 55.82)),
        (0.0, 0.4, None),
        (0.0, d15, None),  # 15: stop
        (5.124, 2.27, (1.5712, 67.93)),
        (-8.214, 0.05, None),
        (7.873, 0.69, (1.90936, 20.78)),
        (4.0, d19, None),
        (16.931, 0.6, (1.85596, 20.19)),  # 20
        (4.835, d21, None),
        (36.404, 2.11, (1.63493, 23.9)),
        (-14.649, 0.0, None),
        (0.0, 0.2, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, d26, None),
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
