"""Zoom lens, 7 elements, 6.6 to 31.76 mm, f/4.47 to 5.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d13, d15
    1: (1.18, 12.07, 4.74, 3.31),
    2: (7.61, 5.03, 8.3, 4.3),
    3: (17.27, 0.55, 9.73, 3.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.065, 0.000293685, -1.29521e-05, 2.63539e-07, -7.77717e-10),
    6: (-0.216, -0.000274527, 5.81879e-06, -2.46028e-06, 7.68048e-08),
    10: (-0.052, -0.00129073, -6.12402e-06, 1.86699e-06, 0.0),
    11: (0.0, 0.000799142, 6.5626e-05, 4.48582e-06, 6.32654e-08),
    14: (-0.88, 3.32538e-05, 3.03636e-05, -2.12591e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (21.447, 0.8, 1.92286),  # 1
        (16.568, 0.33, None),
        (19.065, 3.0, 1.72916),
        (-635.214, d4, None),
        (-27.371, 1.0, 1.883),  # 5
        (5.547, 1.71, None),
        (10.368, 2.16, 1.92286),
        (32.087, d8, None),
        (0.0, 0.1, None),
        (4.015, 2.14, 1.58313),  # 10
        (-20.737, 0.07, None),
        (6.067, 1.07, 1.92286),
        (3.042, d13, None),
        (13.673, 2.68, 1.52542),
        (-65.892, d15, None),  # 15
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 19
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
