"""Zoom lens, 20 elements, 14 to 168 mm, f/1.59 to 1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.7  # no value depends on it

POSITIONS = {  # d8, d15, d22, d24, d37
    1: (4.715, 111.188, 2.5, 4.35, 49.97696),
    2: (21.157, 89.0, 7.239, 5.356, 49.98174),
    3: (42.797, 57.063, 7.812, 15.082, 49.9934),
    4: (61.579, 24.311, 2.5, 34.362, 50.00617),
    5: (66.233, 11.069, 1.679, 43.771, 50.00785),
    6: (68.69, 4.204, 2.5, 47.358, 50.00429),
}


def rows(d8, d15, d22, d24, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (1130.8, 4.0, 1.80518),  # 1
        (132.87, 5.0, None),
        (143.28, 23.0, 1.5924),
        (-930.86, 0.2, None),
        (204.39, 12.8, 1.6968),  # 5
        (6796.7, 0.2, None),
        (128.05, 12.4, 1.713),
        (819.48, d8, None),
        (477.35, 1.5, 1.713),
        (52.431, 8.5, None),  # 10
        (-78.812, 1.5, 1.713),
        (70.27, 6.8, None),
        (-73.176, 1.5, 1.6968),
        (53.049, 8.3, 1.80518),
        (-208.93, d15, None),  # 15
        (-217.76, 4.5, 1.62299),
        (-93.592, 0.2, None),
        (1197.6, 2.0, 1.80518),
        (59.936, 12.5, 1.62299),
        (-112.29, 0.2, None),  # 20
        (87.756, 9.5, 1.62299),
        (-179.08, d22, None),
        (-477.19, 4.3, 1.5924),
        (-191.0, d24, None),
        (0.0, 6.5, None),  # 25
        (-48.649, 2.0, 1.80235),
        (20.033, 9.0, 1.80518),
        (2240.4, 2.0, 1.7335),
        (303.32, 31.0, None),
        (-64.753, 2.0, 1.84666),  # 30
        (57.53, 1.0, None),
        (60.594, 11.5, 1.48749),
        (-29.202, 0.2, None),
        (120.19, 6.5, 1.51633),
        (-125.07, 0.2, None),  # 35
        (46.992, 6.0, 1.51633),
        (1042.3, d37, None),  # 37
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
