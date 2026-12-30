"""Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d24
    1: (1.0, 40.808, 22.376, 4.181, 6.33261),
    2: (23.87, 17.938, 20.186, 6.371, 6.332414),
    3: (40.808, 1.0, 23.556, 3.0, 6.332521),
}


def rows(d5, d10, d15, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (164.7468, 1.5, 1.80518),  # 1
        (65.8749, 9.9, 1.60311),
        (-184.0637, 0.15, None),
        (48.6323, 5.2, 1.6968),
        (101.2168, d5, None),  # 5
        (57.6084, 1.0, 1.7725),
        (18.9625, 7.3, None),
        (-24.963, 1.0, 1.6779),
        (28.185, 4.0, 1.84666),
        (-260.2746, d10, None),  # 10
        (1399.3348, 4.2, 1.7725),
        (-29.801, 1.1, None),
        (-22.4006, 1.2, 1.84666),
        (-39.0155, 1.5, None),
        (0.0, d15, None),  # 15
        (355.6424, 3.8, 1.7725),
        (-43.8189, 0.15, None),
        (41.1951, 6.8, 1.6968),
        (-29.4069, 1.2, 1.84666),
        (-238.5031, d20, None),  # 20
        (0.0, 14.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 6.0, 1.51633),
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
