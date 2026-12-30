"""Zoom lens, 11 elements, 7.21 to 20.38 mm, f/1.8 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d10, d19, d24
    1: (39.86, 1.2, 6.153817),
    2: (23.91, 9.04, 6.16467),
    3: (3.87, 37.01, 6.158885),
}


def rows(d10, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (93.59, 4.0, 1.60311),  # 1
        (-1162.871, 0.15, None),
        (51.644, 2.3, 1.804),
        (14.517, 7.2, None),
        (1193.208, 3.2, 1.6727),  # 5
        (-39.958, 0.9, None),
        (-57.505, 1.4, 1.83481),
        (21.984, 1.2, None),
        (18.05, 3.0, 1.84666),
        (28.299, d10, None),  # 10
        (0.0, 1.6, None),
        (41.699, 8.5, 1.7725),
        (-57.226, 2.28, None),
        (-16.778, 13.3, 1.51633),
        (-29.208, 0.15, None),  # 15
        (244.688, 1.4, 1.84666),
        (25.824, 2.7, None),
        (36.251, 5.7, 1.804),
        (-36.251, d19, None),
        (26.18, 1.2, 1.80518),  # 20
        (15.849, 3.8, 1.51633),
        (4169.523, 14.3, None),
        (0.0, 5.4, 1.51633),
        (0.0, d24, None),  # 24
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
