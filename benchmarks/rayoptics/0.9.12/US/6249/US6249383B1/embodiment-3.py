"""Zoom lens, 10 elements, 28.8 to 54.3 mm, f/4.1 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d25
    1: (24.105, 8.545, 1.999374),
    2: (11.294, 16.053, 1.949497),
    3: (2.0, 26.472, 1.749309),
}


def rows(d6, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (43.616, 1.4, 1.67003),  # 1
        (16.0, 6.1, None),
        (-89.833, 1.2, 1.744),
        (90.321, 1.1, None),
        (29.006, 3.2, 1.70055),  # 5
        (125.79, d6, None),
        (0.0, 1.0, None),
        (32.893, 2.4, 1.691),
        (-68.245, 0.15, None),
        (16.011, 3.5, 1.6228),  # 10
        (34.207, 2.3, None),
        (-108.225, 4.0, 1.80518),
        (15.185, 2.1, None),
        (161.817, 2.0, 1.6398),
        (-25.266, d15, None),  # 15
        (44.996, 4.154, 1.62396),
        (-129.963, 1.607, None),
        (413.44, 1.0, 1.85),
        (64.99, 2.981, None),
        (-119.252, 1.0, 1.84666),  # 20
        (92.55, 1.626, None),
        (0.0, 3.5, 1.5168),
        (0.0, 0.5, None),
        (0.0, 15.0, 1.5168),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
