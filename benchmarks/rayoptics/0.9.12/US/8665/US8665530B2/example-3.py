"""US8665530B2/example-3: zoom lens, 10 elements, 6.29 to 13.84 mm, f/3.52 to 3.99. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d12, d15, d19, d21, d26
    1: (6.29, 3.52, 0.3, 5.12, 4.41, 4.66, 2.09, 0.964641),
    2: (10.64, 4.36, 2.66, 2.75, 2.44, 4.49, 4.23, 0.956135),
    3: (18.0, 4.27, 5.12, 0.3, 0.8, 4.58, 5.78, 0.936702),
    4: (8.18, 3.89, 1.56, 3.86, 3.49, 4.59, 3.08, 0.957175),
    5: (13.84, 3.99, 3.75, 1.67, 1.4, 4.49, 5.28, 0.92414),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.75, -9.00224e-06, -7.85006e-07, -2.3555e-09),
    13: (-3.586, 2.10649e-04, -3.26039e-05, 2.19504e-06),
    16: (-2.046, 9.94381e-04, -5.98107e-06, -1.31721e-06),
    17: (0.334, 1.56279e-03, -1.78961e-05, -8.58221e-07),
    20: (-5.0, 5.13699e-04, -1.42025e-04, 1.14173e-05),
    21: (5.0, 4.00731e-04, -8.42378e-05, 1.07902e-05),
    22: (4.901, -7.22257e-04, -2.68119e-07, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d19, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (70.013, 0.7, (1.94595, 17.98)),
        (10.002, 1.29, None),
        (0.0, 7.3, (1.84666, 23.78)),
        (0.0, 0.2, None),  # 5
        (12.935, 1.63, (1.8061, 40.88)),
        (-17.396, d7, None),
        (-20.526, 0.5, (1.83481, 42.71)),
        (15.585, 0.49, None),
        (-28.995, 0.5, (1.804, 46.57)),  # 10
        (7.235, 1.21, (1.92286, 18.9)),
        (24.657, d12, None),
        (13.935, 0.9, (1.53367, 55.82)),
        (0.0, 0.4, None),
        (0.0, d15, None),  # 15: stop
        (4.565, 2.6, (1.497, 81.54)),
        (-7.576, 0.72, None),
        (7.336, 0.7, (1.92286, 20.88)),
        (3.75, d19, None),
        (-20.0, 0.6, (1.63493, 23.9)),  # 20
        (19.57, d21, None),
        (12.104, 1.09, (1.63493, 23.9)),
        (68.084, 0.0, None),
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
