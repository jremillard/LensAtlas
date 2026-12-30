"""Zoom lens, 17 elements, 7.26 to 74.75 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d30
    1: (1.57613, 35.33624, 27.90225, 2.01227, 4.3506),
    2: (10.58693, 14.67575, 18.46229, 6.50604, 6.30937),
    3: (29.66082, 7.05728, 13.50552, 11.6408, 6.83154),
    4: (47.22031, 3.95447, 9.05177, 16.22329, 6.23847),
    5: (57.38048, 2.57253, 1.02205, 23.37367, 5.6366),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 2.2685e-05, -9.9328e-09, 6.5515e-11),
    18: (0.0, -1.5955e-05, 1.031533e-08, -9.0638e-11),
    26: (0.0, -1.7668e-05, -1.6378e-09, 5.8919e-11),
}  # fmt: skip


def rows(d6, d14, d17, d22, d30):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (133.2906, 2.6, 1.84666),  # 1
        (79.719, 0.4683, None),
        (88.0849, 6.7955, 1.497),
        (-928.245, 0.2, None),
        (61.1424, 5.7149, 1.60311),  # 5
        (290.998, d6, None),
        (858.6153, 1.7, 1.7725),
        (17.2556, 8.7043, None),
        (-65.5194, 0.2, 1.53508),
        (-103.0065, 1.3, 1.7725),  # 10
        (207.4789, 3.9972, None),
        (-29.5057, 1.2706, 1.60311),
        (-34720.0, 4.4191, 1.84666),
        (-39.4285, d14, None),
        (-14.2222, 1.3, 1.7725),  # 15
        (-15.6911, 0.9994, None),
        (0.0, d17, None),
        (29.1466, 5.3713, 1.497),
        (-55.21, 0.1, None),
        (-2878.6841, 1.0357, 1.69895),  # 20
        (26.7931, 5.3045, 1.618),
        (-52.961, d22, None),
        (-72.6679, 0.9, 1.51633),
        (14.0385, 3.1899, 1.84666),
        (23.1764, 7.59111, None),  # 25
        (34.1187, 4.0924, 1.497),
        (-27.1159, 0.15, None),
        (-179.2221, 4.5403, 1.618),
        (-13.8901, 1.0, 1.84666),
        (-48.2993, d30, None),  # 30
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),  # 35
        (0.0, 1.24, None),  # 36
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
