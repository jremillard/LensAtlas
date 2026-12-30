"""Zoom lens, 7 elements, 6.55 to 31.34 mm, f/3.25 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (0.98, 8.5, 2.77, 4.14),
    2: (6.17, 3.55, 3.54, 6.03),
    3: (10.16, 1.0, 13.19, 3.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.04557e-05, 4.78766e-08, -3.29005e-09, 7.61743e-11),
    2: (0.0, 0.000102541, -6.32316e-07, 4.94778e-09, -4.47738e-12),
    3: (0.0, 0.000438031, 6.87497e-06, -5.54821e-07, 1.06885e-08),
    4: (0.0, -0.000246251, 1.68652e-05, -1.46504e-06, -2.60311e-09),
    8: (0.519, -0.00140739, -5.08831e-05, -9.03189e-07, -1.12315e-06),
    9: (0.0, -0.000727152, -4.73951e-05, -7.52743e-07, -8.73382e-07),
    13: (0.0, 0.000521208, -8.23673e-06, 0.0, 0.0),
    14: (0.0, 0.00101251, -1.72933e-05, 8.01285e-08, -3.51319e-09),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.576, 3.1, 1.497),  # 1
        (-34.901, d2, None),
        (-12.242, 0.8, 1.8061),
        (5.092, 1.0, None),
        (7.035, 1.76, 1.92286),  # 5
        (13.136, d6, None),
        (0.0, 0.06, None),
        (7.206, 1.8, 1.7725),
        (-16.361, 0.1, None),
        (7.946, 1.6, 1.72916),  # 10
        (72.753, 0.7, 1.84666),
        (3.957, d12, None),
        (9.054, 1.8, 1.69895),
        (60.902, d14, None),
        (0.0, 0.81, 1.54771),  # 15
        (0.0, 0.57, None),
        (0.0, 0.47, 1.51633),
        (0.0, 0.59, None),  # 18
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
