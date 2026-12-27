"""US8320052B2/example-6: zoom lens, 13 elements, 14.38 to 41.23 mm, f/3.37 to 6.41. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d19, d22
    1: (14.38, 3.37, 31.09, 2.12, 3.5),
    2: (24.25, 4.7, 15.73, 1.72, 19.36),
    3: (41.23, 6.41, 1.0, 15.4, 20.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.538, -1.18539e-05, -2.04484e-07, 2.0549e-09, -1.12439e-11, 2.2442e-14),
    9: (-0.21, 3.00565e-05, -8.44416e-08, 9.19833e-09, -8.10982e-11, 0.0),
    18: (-2.6, 2.65903e-06, 5.41781e-07, -7.0359e-08, 6.75942e-10, 0.0),
    19: (9.138, 5.79735e-05, 1.07032e-06, -4.36785e-08, 4.75773e-10, 0.0),
    22: (0.0, 1.024e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d19, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (297.95, 1.85, (1.7725, 45)),  # 1
        (19.92, 3.29, None),
        (45.013, 2.0, (1.58313, 59.38)),
        (16.01, 8.29, None),
        (32.171, 2.5, (1.84666, 23.78)),  # 5
        (79.661, d6, None),
        (36.332, 2.31, (1.883, 40.76)),
        (-96.327, 2.19, None),
        (13.839, 4.0, (1.497, 81.54)),
        (-66.262, 1.0, (1.91082, 35.25)),  # 10
        (25.898, 1.43, None),
        (0.0, 2.67, None),  # 12: stop
        (-113.139, 1.0, (1.5927, 35.31)),
        (12.543, 0.49, None),
        (10.536, 3.0, (1.51633, 64.14)),  # 15
        (20.0, 1.0, (1.53172, 48.84)),
        (15.249, 0.67, None),
        (13.789, 6.16, (1.497, 81.61)),
        (-74.236, d19, None),
        (91.35, 1.0, (1.801, 34.97)),  # 20
        (18.744, 1.0, (1.63387, 23.38)),
        (38.251, d22, None),
        (-215.57, 3.5, (1.757, 47.82)),
        (-32.474, 10.0, None),
        (0.0, 4.8, (1.51633, 64.14)),  # 25
        (0.0, 1.5, None),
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
