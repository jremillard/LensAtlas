"""Zoom lens, 8 elements, 6.88 to 32.74 mm, f/3.5 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d2, d6, d10, d14, d16
    1: (0.89, 15.23, 3.19, 1.54, 3.68),
    2: (5.18, 5.44, 1.75, 2.81, 6.98),
    3: (11.53, 0.83, 0.84, 9.36, 5.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.181, -8.57574e-06, -7.82249e-08, 0.0, 0.0),
    3: (0.0, 1.10987e-05, -4.9105e-06, 1.60547e-07, -1.66139e-09),
    4: (-0.493, 9.91402e-05, -1.69454e-05, 6.83506e-07, -1.01924e-08),
    8: (0.0, 0.000243443, 1.43998e-05, -7.11208e-07, 2.68891e-08),
    10: (-3.524, 0.00199233, 6.32258e-05, 6.8411e-06, -2.47957e-07),
    15: (0.492, -9.12405e-05, 4.85305e-06, -1.68891e-07, 1.70462e-09),
}  # fmt: skip


def rows(d2, d6, d10, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (16.55, 3.56, 1.497),  # 1
        (-85.794, d2, None),
        (-46.004, 0.9, 1.883),
        (5.533, 1.26, None),
        (7.789, 2.1, 1.92286),  # 5
        (14.071, d6, None),
        (0.0, 0.1, None),
        (5.974, 3.2, 1.77377),
        (-8.176, 0.57, 1.7552),
        (12.214, d10, None),  # 10
        (14.897, 1.33, 1.90366),
        (-31.188, 0.71, None),
        (-28.745, 0.51, 1.92286),
        (9.004, d14, None),
        (14.991, 1.05, 1.92286),  # 15
        (-88.443, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 20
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
