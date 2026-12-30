"""Wide zoom lens, f = 7 to 29.4569 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.35  # no value depends on it

POSITIONS = {  # d10, d20, d27, d34
    1: (9.6788, 1.754, 21.8251, 4.1628),
    2: (2.0483, 23.254, 0.3251, 11.7933),
}


def rows(d10, d20, d27, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (-9380.86966, 1.6, 1.804),  # 1
        (48.35126, 6.4, None),
        (-1050.86624, 5.6, 1.80518),
        (-68.75278, 0.1, None),
        (-153.81599, 1.4, 1.64),  # 5
        (54.10388, 5.2, None),
        (-164.56624, 1.3, 1.7725),
        (457.0733, 0.1, None),
        (153.89085, 2.4, 1.80518),
        (237.65512, d10, None),  # 10
        (478.12195, 4.2, 1.64),
        (-111.48144, 0.1, None),
        (1205.66067, 1.2, 1.80518),
        (109.32018, 4.4, 1.62041),
        (-402.80488, 0.1, None),  # 15
        (211.06669, 1.2, 1.80518),
        (54.32187, 6.2, 1.62041),
        (-78.11129, 0.1, None),
        (38.01292, 6.0, 1.64),
        (-238.69474, d20, None),  # 20
        (24.90822, 1.0, 1.7725),
        (13.09838, 2.9, None),
        (249.88467, 0.9, 1.7725),
        (38.97292, 2.9, None),
        (-14.72044, 0.9, 1.7725),  # 25
        (200.62033, 2.6, 1.92286),
        (-32.01625, d27, None),
        (-32.10635, 2.7, 1.48749),
        (-27.5581, 0.1, None),
        (41.00716, 4.5, 1.64),  # 30
        (-15.23632, 0.75, 1.80518),
        (-35.7037, 0.1, None),
        (28.16077, 3.1, 1.48749),
        (-147.83645, d34, None),
        (-26.70816, 0.6, 1.6516),  # 35
        (18.83522, 2.1, 1.69895),
        (21.08466, 4.0, None),
        (-36.39036, 0.7, 1.64),
        (269.39655, 3.6, 1.69895),
        (-17.26672, 13.0, None),  # 40
        (31.3547, 5.2, 1.48749),
        (-16.4189, 1.0, 1.7552),
        (-20.85642, 0.1, None),
        (145.33187, 4.2, 1.51633),
        (-15.91496, 0.8, 1.7552),  # 45
        (137.89299, 0.1, None),
        (19.60462, 2.7, 1.48749),
        (186.30884, 2.0, None),
        (0.0, 10.0, 1.695),
        (0.0, 4.1453, None),  # 50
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
print(json.dumps(out))
