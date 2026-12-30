"""Zoom lens, 12 elements, 5.07 to 24.36 mm, f/3.57 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d22, d24
    1: (0.62, 9.22, 5.48, 1.2, 1.5, 6.2),
    2: (5.85, 3.99, 2.95, 3.73, 2.87, 4.85),
    3: (9.34, 0.5, 2.0, 4.67, 7.13, 0.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.53167e-05, 6.73299e-08, -1.48711e-08, 3.66378e-10),
    6: (0.0, -5.25033e-06, 2.18132e-08, -1.66552e-08, 3.55386e-10),
    13: (0.0, -0.00033084, 7.90045e-06, -5.61066e-07, 0.0),
    14: (0.0, 0.000780751, 4.28306e-05, -1.36643e-06, 1.90915e-07),
    15: (0.0, 0.00119333, 5.88925e-05, -2.63057e-06, 4.53565e-07),
    23: (0.0, 3.41413e-05, 5.09238e-06, 5.29029e-07, -3.81169e-08),
    24: (0.0, 0.000132425, -1.33316e-06, -3.82571e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d19, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (-255.695, 0.8, 2.00069),  # 1
        (12.002, 2.11, None),
        (0.0, 11.0, 1.84666),
        (0.0, 0.2, None),
        (37.472, 2.5, 1.58913),  # 5
        (-17.743, 0.1, None),
        (16.458, 2.28, 1.603),
        (-65.216, d8, None),
        (-31.587, 0.5, 1.883),
        (10.789, 0.5, None),  # 10
        (56.301, 1.78, 1.92286),
        (-9.569, 0.5, 1.864),
        (13.195, d13, None),
        (9.664, 1.7, 1.77377),
        (68.098, 0.9, None),  # 15
        (0.0, d16, None),
        (17.931, 2.39, 1.7725),
        (-7.812, 0.5, 1.84666),
        (-21.3, d19, None),
        (10.715, 1.93, 1.618),  # 20
        (-14.315, 0.48, 1.90366),
        (5.573, d22, None),
        (71.568, 2.49, 1.58913),
        (-8.462, d24, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.39, None),  # 28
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
