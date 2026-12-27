"""US8879162B2/example-3: zoom lens, 5 elements, 4.88 to 18.74 mm, f/2.95 to 6.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9, d11
    1: (4.88, 2.95, 11.28, 2.41, 4.27),
    2: (9.31, 4.22, 4.91, 8.46, 3.24),
    3: (18.74, 6.66, 0.76, 18.16, 3.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.02354e-04, -1.54766e-05, 1.24503e-07, 0.0),
    2: (-0.687, 3.9091e-04, 3.69947e-05, -1.06912e-06, 0.0),
    3: (0.0, -1.17271e-03, 0.0, 0.0, 0.0),
    4: (0.0, -1.1518e-03, 2.07735e-06, -2.39987e-07, 5.32718e-09),
    6: (-0.038, -1.63619e-03, -5.38827e-05, -7.46946e-06, 0.0),
    7: (0.0, 1.33473e-03, -1.2095e-04, 5.48702e-06, 0.0),
    9: (0.0, 1.84642e-04, 2.15165e-04, 0.0, 0.0),
    11: (0.0, 6.95014e-04, -1.58986e-05, 4.76348e-07, -5.00332e-09),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-18.212, 0.96, (1.5311, 55.91)),  # 1
        (5.012, 1.28, None),
        (7.195, 1.36, (1.63493, 23.9)),
        (14.0, d4, None),
        (0.0, 0.7, None),  # 5: stop
        (3.846, 1.47, (1.58313, 59.38)),
        (-13.22, 0.1, None),
        (9.17, 1.32, (1.63493, 23.9)),
        (2.992, d9, None),
        (-40.0, 1.6, (1.5311, 55.91)),  # 10
        (-7.654, d11, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.3, None),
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
