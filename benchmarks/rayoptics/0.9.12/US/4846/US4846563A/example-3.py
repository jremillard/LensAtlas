"""Zoom lens, 14 elements, 1 to 5.56 mm, f/1.6 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.0918, 1.5584, 0.235, 1.177387),
    2: (1.5297, 0.2615, 0.0939, 1.177562),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (4.9866, 0.0956, 1.80518),  # 1
        (2.4194, 0.5099, 1.51633),
        (-10.3364, 0.012, None),
        (2.1493, 0.3665, 1.60311),
        (12.1034, d5, None),  # 5
        (5.6408, 0.0637, 1.6968),
        (0.93, 0.2752, None),
        (-1.1983, 0.0637, 1.6968),
        (1.1988, 0.231, 1.84666),
        (10.8187, d10, None),  # 10
        (-2.2007, 0.0797, 1.713),
        (-40.7745, d12, None),
        (9.4928, 0.3585, 1.6968),
        (-1.7292, 0.0797, None),
        (0.0, 0.1593, None),  # 15
        (3.139, 0.2788, 1.65844),
        (-7.0677, 0.1502, None),
        (-1.803, 0.0876, 1.84666),
        (-6.3846, 0.012, None),
        (1.599, 0.3027, 1.56384),  # 20
        (7.3765, 0.8126, None),
        (4.2344, 0.0637, 1.834),
        (1.2054, 0.07, None),
        (1.7071, 0.3266, 1.51823),
        (-2.353, 0.012, None),  # 25
        (3.0106, 0.1434, 1.51742),
        (-95.6033, 0.3187, None),
        (0.0, 0.3187, 1.51633),
        (0.0, d29, None),  # 29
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
