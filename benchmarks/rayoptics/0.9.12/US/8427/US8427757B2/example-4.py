"""Zoom lens, 13 elements, 5.11 to 48.95 mm, f/3.87 to 6.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19
    1: (1.0, 15.0, 6.95, 4.21),
    2: (9.54, 6.46, 3.21, 7.95),
    3: (15.54, 0.46, 2.61, 8.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 5.90087e-06, 7.00893e-08, 1.31987e-09, -7.21474e-12),
    6: (0.0, -5.54274e-06, -4.23044e-08, 1.28571e-09, -1.27928e-24),
    7: (0.0, -2.64453e-05, -1.90221e-07, 2.12647e-11, 7.84124e-26),
    9: (-0.074, 0.000753985, 1.5873e-05, -6.16945e-07, -9.09258e-26),
    10: (0.0, -0.000214093, 2.30259e-05, -2.9197e-07, -3.6835e-25),
    14: (2.066, -0.000391199, -9.37348e-06, 1.38175e-07, 1.93639e-26),
    15: (2.468, 4.07172e-05, -5.91157e-06, 4.0398e-07, 2.56493e-26),
    17: (-2.32, -0.000167478, 4.49663e-08, 3.31893e-07, -5.84793e-25),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (86.203, 0.3, 2.00069),  # 1
        (14.353, 2.45, None),
        (0.0, 12.0, 1.90366),
        (0.0, 0.21, None),
        (-225.129, 1.57, 1.7432),  # 5
        (-21.735, 0.2, None),
        (14.371, 2.83, 1.497),
        (-43.962, d8, None),
        (-8.095, 0.3, 1.902),
        (9.41, 0.5, None),  # 10
        (14.021, 2.18, 1.94595),
        (-7.657, 0.3, 1.883),
        (14.8, d13, None),
        (10.105, 1.58, 1.61881),
        (-62.641, 0.2, None),  # 15
        (0.0, d16, None),
        (14.907, 3.0, 1.497),
        (-5.525, 0.3, 1.85026),
        (-8.743, d19, None),
        (-90.671, 0.3, 2.00069),  # 20
        (4.354, 2.71, 1.51633),
        (57.22, 5.6, None),
        (26.403, 0.3, 1.788),
        (13.733, 2.39, 2.00178),
        (-21.497, 0.2, None),  # 25
        (0.0, 0.5, 1.5488),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.37, None),  # 29
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
