"""US8928993B2/example-3: zoom lens, 10 elements, 5.05 to 19.49 mm, f/1.85 to 2.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d17, d19
    1: (5.05, 1.85, 0.3, 19.58, 3.33, 3.82),
    2: (9.5, 2.22, 4.91, 7.86, 5.35, 5.31),
    3: (19.49, 2.82, 14.26, 1.15, 9.82, 6.97),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.376e-04, -2.97778e-06, -3.44388e-08),
    11: (0.0, 7.33111e-05, -2.67414e-06, 0.0),
    17: (0.0, 8.08396e-05, 8.15239e-07, 0.0),
    18: (0.0, -9.67408e-05, -7.54455e-07, 2.45503e-08),
}  # fmt: skip


def rows(d2, d8, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.61, 1.98, (1.437, 95.1)),  # 1
        (-62.539, d2, None),
        (-177.607, 0.4, (1.883, 40.76)),
        (8.662, 3.16, None),
        (-30.819, 0.4, (1.72916, 54.68)),  # 5
        (106.371, 0.19, None),
        (18.181, 1.57, (1.92286, 18.9)),
        (107.134, d8, None),
        (0.0, 0.1, None),  # 9: stop
        (8.164, 1.8, (1.7432, 49.29)),  # 10
        (2266.058, 0.1, None),
        (7.396, 1.74, (1.883, 40.76)),
        (52.632, 0.4, (1.84666, 23.78)),
        (4.647, 1.7, None),
        (-19.473, 0.4, (1.60342, 38.03)),  # 15
        (20.125, 1.15, (1.7432, 49.29)),
        (-17.07, d17, None),
        (10.632, 1.38, (1.52542, 55.78)),
        (38.861, d19, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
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
