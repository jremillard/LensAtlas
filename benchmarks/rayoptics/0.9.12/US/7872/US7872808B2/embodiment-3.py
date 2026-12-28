"""US7872808B2/embodiment-3: zoom lens, 8 elements, 5.13 to 34.37 mm, f/2.88 to 5.37. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d13, d15, d17
    1: (5.13, 2.88, 0.66, 22.84, 8.12, 1.3, 0.976998),
    2: (15.36, 4.06, 12.38, 6.68, 11.25, 4.81, 0.995853),
    3: (34.37, 5.37, 25.04, 1.5, 16.4, 7.38, 1.05068),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-14.8416, 3.0275e-06, -2.03458e-08, 2.50782e-10, -1.54032e-12),
    4: (0.0, 1.58639e-05, -9.08843e-07, -3.68035e-09, 5.08614e-12),
    5: (-0.107694, -2.55917e-04, 7.05217e-06, 3.60471e-08, -7.80864e-09),
    6: (0.0, -3.76209e-04, 5.73616e-06, 5.14023e-08, -1.63039e-09),
    7: (0.0, -3.67155e-04, 2.20449e-06, 7.67983e-08, -1.71934e-09),
    9: (0.381628, -6.15598e-04, -1.32764e-05, -5.92384e-07, 0.0),
    10: (-16.2077, 1.38585e-04, -1.38644e-06, 0.0, 0.0),
    14: (-6.17633, -3.39938e-04, -2.91859e-06, -1.2131e-08, -2.71496e-09),
    15: (0.0, -7.3284e-04, 2.24396e-06, -1.2451e-08, -2.64574e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (160.365, 2.42, (1.8352, 53)),  # 1
        (-51.2, 0.05, (1.62524, 25.2)),
        (-101.718, d3, None),
        (53.35, 0.8, (2.1625, 34.8)),
        (6.669, 1.92, None),  # 5
        (11.071, 1.93, (2.2326, 16.9)),
        (18.885, d7, None),
        (0.0, -0.6, None),  # 8: stop
        (5.993, 1.74, (1.56907, 71.3)),
        (-27.258, 0.1, None),  # 10
        (4.547, 1.03, (1.497, 81.5)),
        (6.0, 0.5, (1.84666, 23.8)),
        (3.454, d13, None),
        (14.374, 1.6, (1.864, 40.6)),
        (31.531, d15, None),  # 15
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d17, None),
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
