"""US8416505B2/example-4: zoom lens, 11 elements, 4.41 to 88.38 mm, f/2.93 to 6.71. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21, d25
    1: (4.41, 2.93, 0.46, 14.39, 3.9, 0.41, 1.0, 0.51),
    2: (12.24, 4.55, 7.61, 8.3, 3.99, 6.19, 1.33, 0.55),
    3: (88.38, 6.71, 22.03, 0.54, 3.97, 13.44, 0.75, 0.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -8.60497e-04, -1.99413e-05, -2.00308e-06),
    14: (0.0, 4.63011e-05, -1.65346e-05, -2.22887e-06),
    21: (0.0, 1.86983e-03, -5.15517e-05, 1.14256e-06),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.605, 0.83, (1.801, 34.97)),  # 1
        (17.88, 3.0, (1.497, 81.54)),
        (188.328, 0.15, None),
        (19.808, 2.23, (1.497, 81.54)),
        (132.819, d5, None),  # 5
        (-117.028, 0.4, (1.883, 40.76)),
        (5.98, 2.47, None),
        (-16.68, 0.4, (1.72916, 54.68)),
        (17.12, 0.2, None),
        (11.441, 1.13, (1.94595, 17.98)),  # 10
        (72.766, d11, None),
        (0.0, 0.66, None),  # 12: stop
        (5.494, 2.84, (1.58313, 59.38)),
        (-40.404, 0.63, None),
        (15.696, 0.4, (1.90366, 31.31)),  # 15
        (4.16, 3.14, (1.51633, 64.14)),
        (-8.145, d17, None),
        (-4.424, 0.4, (1.51633, 64.14)),
        (19.387, d19, None),
        (33.604, 3.04, (1.53071, 55.6)),  # 20
        (-6.305, d21, None),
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
