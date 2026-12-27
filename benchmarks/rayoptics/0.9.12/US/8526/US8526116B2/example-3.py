"""US8526116B2/example-3: zoom lens, 11 elements, 5.01 to 48.18 mm, f/3.99 to 6.81. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d14, d15, d20, d22
    1: (5.01, 3.99, 0.5, 13.22, 5.33, 9.29, 1.15),
    2: (14.01, 6.06, 6.34, 7.37, 1.4, 11.2, 3.17),
    3: (48.18, 6.81, 12.94, 0.78, 0.93, 3.66, 11.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.68593e-05, -2.08825e-07, -2.60631e-09, 0.0),
    6: (0.0, -7.72156e-06, -2.45929e-07, -3.49853e-09, 0.0),
    9: (0.0, -3.40844e-04, 8.15533e-06, 1.31968e-09, 0.0),
    10: (0.0, -1.37937e-03, -5.08949e-05, 2.12493e-07, -2.74517e-07),
    16: (0.0, -2.70089e-04, -6.54167e-06, -4.3411e-08, 0.0),
    17: (0.0, 1.45744e-04, -8.09878e-06, 1.63509e-07, 0.0),
    20: (0.0, 1.43426e-04, 3.0158e-06, -3.98364e-07, 0.0),
    23: (0.0, -4.60178e-04, 2.72937e-05, -1.21822e-06, -5.38348e-10),
    24: (0.0, 2.73798e-04, -6.72354e-09, -5.96964e-07, -2.03935e-10),
}  # fmt: skip


def rows(d8, d14, d15, d20, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-36.182, 0.6, (1.91082, 35.25)),  # 1
        (26.698, 1.3, None),
        (0.0, 12.5, (1.90366, 31.32)),
        (0.0, 0.2, None),
        (27.415, 2.51, (1.4971, 81.56)),  # 5
        (-20.194, 0.2, None),
        (14.115, 2.3, (1.497, 81.61)),
        (-75.293, d8, None),
        (19.065, 0.4, (1.85135, 40.1)),
        (4.007, 3.03, None),  # 10
        (-5.658, 0.4, (1.7725, 49.6)),
        (-10.96, 0.2, None),
        (34.741, 1.29, (1.92286, 20.88)),
        (-21.223, d14, None),
        (0.0, d15, None),  # 15: stop
        (6.618, 2.25, (1.58313, 59.38)),
        (-400.19, 2.85, None),
        (35.885, 0.4, (1.91082, 35.25)),
        (4.908, 2.5, (1.4971, 81.56)),
        (-9.691, d20, None),  # 20
        (-10.122, 0.4, (1.883, 40.76)),
        (58.737, d22, None),
        (18.828, 2.25, (1.53071, 55.69)),
        (-10.493, 0.6, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
