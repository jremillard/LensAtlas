"""US8416505B2/example-1: zoom lens, 11 elements, 4.34 to 70.83 mm, f/2.93 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21, d25
    1: (4.34, 2.93, 0.46, 15.75, 3.21, 0.82, 2.0, 0.54),
    2: (13.16, 4.45, 8.23, 7.58, 3.74, 6.3, 2.49, 0.44),
    3: (70.83, 5.76, 21.65, 0.54, 4.0, 10.81, 1.5, 0.62),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -7.53708e-04, -2.07762e-05, -1.93232e-06),
    14: (0.0, 2.83429e-04, -2.64067e-05, -1.88441e-06),
    21: (0.0, 1.07927e-03, -1.41822e-05, 4.15097e-07),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.178, 0.83, (1.801, 34.97)),  # 1
        (18.031, 3.0, (1.497, 81.54)),
        (170.79, 0.15, None),
        (19.566, 2.23, (1.497, 81.54)),
        (101.299, d5, None),  # 5
        (11894.827, 0.4, (1.883, 40.76)),
        (5.702, 2.37, None),
        (-23.961, 0.4, (1.72916, 54.68)),
        (16.197, 0.2, None),
        (10.678, 1.13, (1.94595, 17.98)),  # 10
        (39.196, d11, None),
        (0.0, 0.66, None),  # 12: stop
        (6.275, 2.98, (1.58313, 59.38)),
        (-18.669, 0.78, None),
        (20.888, 0.4, (1.90366, 31.31)),  # 15
        (4.562, 2.79, (1.51633, 64.14)),
        (-7.103, d17, None),
        (-6.039, 0.4, (1.51633, 64.14)),
        (8.557, d19, None),
        (136.416, 2.34, (1.53071, 55.6)),  # 20
        (-6.448, d21, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d25, None),  # 25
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
