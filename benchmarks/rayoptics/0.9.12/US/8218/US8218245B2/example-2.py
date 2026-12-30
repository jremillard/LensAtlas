"""Zoom lens, 16 elements, 14.28 to 147.00 mm, f/3.64 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d15, d21, d28
    1: (1.5, 20.87, 11.38, 0.34),
    2: (15.0, 12.62, 6.79, 10.99),
    3: (30.37, 7.65, 3.86, 23.61),
    4: (40.68, 3.83, 1.57, 42.57),
    5: (56.89, 1.11, 1.0, 44.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-8.762, 3.71514e-05, -1.08617e-07, 4.69314e-10, -5.72623e-13),
    22: (-0.419, -2.44119e-05, -1.87312e-07, 1.09982e-09, -3.0075e-12),
    23: (0.86, -1.09348e-05, -1.78033e-07, 1.65893e-09, -4.96813e-12),
    28: (214.764, 2.20719e-05, 4.36036e-09, -5.94779e-10, -7.55665e-12),
}  # fmt: skip


def rows(d6, d15, d21, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (66.328, 2.65, 1.85026),  # 1
        (45.436, 0.25, None),
        (45.25, 7.0, 1.497),
        (299.8, 0.2, None),
        (63.176, 4.7, 1.497),  # 5
        (335.857, d6, None),
        (481.667, 0.08, 1.5194),
        (86.862, 1.4, 1.883),
        (13.436, 5.9, None),
        (-28.537, 1.05, 1.6968),  # 10
        (13.637, 0.01, 1.56384),
        (13.637, 6.0, 1.79504),
        (-40.799, 1.89, None),
        (-15.262, 1.0, 1.65844),
        (-27.963, d15, None),  # 15
        (0.0, 1.51, None),
        (30.272, 3.0, 1.497),
        (-62.692, 0.2, None),
        (34.297, 4.64, 1.58313),
        (-19.038, 1.0, 1.804),  # 20
        (44.212, d21, None),
        (20.025, 3.89, 1.497),
        (-60.938, 1.5, None),
        (-65.716, 2.84, 1.51633),
        (-31.116, 0.27, None),  # 25
        (90.045, 1.0, 1.788),
        (12.216, 5.5, 1.51633),
        (-234.323, d28, None),
        (0.0, 4.57, 1.51633),
        (0.0, 31.02, None),  # 30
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
