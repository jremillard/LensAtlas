"""US8879162B2/example-18: zoom lens, 6 elements, 3.98 to 15.29 mm, f/3.02 to 6.58. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9, d11
    1: (3.98, 3.02, 10.68, 3.42, 3.16),
    2: (7.59, 4.17, 4.37, 8.22, 2.97),
    3: (15.29, 6.58, 0.75, 17.83, 3.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.1422e-04, -7.42017e-06, 0.0, 0.0),
    2: (0.0, -6.80257e-04, 1.85395e-05, 3.27506e-06, 0.0),
    3: (0.0, -1.25677e-03, -6.59311e-05, 1.00599e-05, -3.61301e-07),
    4: (0.0, -9.61788e-04, -5.19308e-05, 6.13359e-06, -3.15407e-07),
    6: (-0.425, 1.40059e-03, 2.54645e-04, -8.89659e-06, 0.0),
    7: (0.0, 7.87603e-03, -2.36842e-03, 1.09604e-04, 0.0),
    8: (0.0, -5.47498e-04, -2.75797e-03, 0.0, 0.0),
    9: (0.0, -3.10134e-03, -1.00404e-04, 0.0, 0.0),
    11: (0.0, 3.19804e-04, -8.29338e-07, -3.58347e-07, 1.14196e-08),
    12: (0.0, 3.00631e-04, -7.68117e-05, 2.34649e-06, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-35.202, 0.5, (1.6779, 55.34)),  # 1
        (4.4, 1.94, None),
        (6.492, 1.57, (1.63493, 23.9)),
        (12.0, d4, None),
        (0.0, 0.7, None),  # 5: stop
        (3.301, 1.9, (1.58313, 59.38)),
        (-16.541, 0.1, None),
        (8.526, 0.59, (1.63493, 23.9)),
        (3.047, d9, None),
        (79.862, 1.6, (1.5311, 55.91)),  # 10
        (-11.016, d11, None),
        (-20.0, 0.6, (1.5311, 55.91)),
        (-20.0, 0.3, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 15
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
