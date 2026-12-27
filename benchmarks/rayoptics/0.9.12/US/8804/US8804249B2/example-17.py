"""US8804249B2/example-17: zoom lens, 12 elements, 5.06 to 24.29 mm, f/1.62 to 2.89. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20, d22
    1: (5.06, 1.62, 0.3, 20.74, 1.2, 2.0, 4.23),
    2: (11.08, 2.09, 6.8, 7.0, 1.7, 2.49, 7.28),
    3: (24.29, 2.89, 15.76, 1.53, 7.91, 5.36, 2.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.72419e-04, 7.44613e-07, -1.93173e-08, 0.0),
    12: (0.0, 1.99335e-04, 4.9553e-07, -9.19351e-09, 0.0),
    18: (0.0, -7.90096e-05, 7.42629e-07, -8.75389e-08, 0.0),
    20: (0.0, 2.84071e-05, 5.68977e-06, -4.57314e-07, 0.0),
    21: (0.0, -1.66922e-06, 2.92808e-06, -8.46943e-08, -4.15537e-10),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.141, 0.6, (1.84666, 23.78)),  # 1
        (20.0, 3.14, (1.72916, 54.68)),
        (191.094, d3, None),
        (79.229, 0.7, (1.883, 40.76)),
        (7.818, 4.72, None),  # 5
        (-21.697, 0.6, (1.883, 40.76)),
        (62.56, 0.2, None),
        (22.812, 1.58, (1.92286, 18.9)),
        (-99.983, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (8.463, 2.59, (1.85135, 40.1)),
        (-55.738, 0.1, None),
        (14.654, 1.3, (2.00069, 25.46)),
        (64.279, 0.4, (1.8081, 22.76)),
        (5.962, 1.51, None),  # 15
        (-148.603, 0.4, (1.68893, 31.07)),
        (5.349, 2.7, (1.618, 63.4)),
        (-11.901, d18, None),
        (-39.047, 0.4, (1.497, 81.54)),
        (24.202, d20, None),  # 20
        (15.551, 1.7, (1.58313, 59.38)),
        (-151.761, d22, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.5, None),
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
