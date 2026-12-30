"""Zoom lens, 17 elements, 1 to 9.5 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.051  # no value depends on it

POSITIONS = {  # d7, d12, d15, d35
    1: (0.145, 5.075, 0.363, 1.479773),
    2: (3.281, 1.275, 1.027, 1.480556),
    3: (4.675, 0.546, 0.363, 1.481974),
}


def rows(d7, d12, d15, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.298, 1.80518),  # 1
        (9.627, 1.269, 1.60311),
        (-29.796, 0.022, None),
        (21.705, 0.671, 1.6935),
        (-54.469, 0.022, None),  # 5
        (5.789, 0.97, 1.6935),
        (15.918, d7, None),
        (6.566, 0.149, 1.7725),
        (1.806, 0.671, None),
        (-2.673, 0.149, 1.713),  # 10
        (2.223, 0.522, 1.80518),
        (31.55, d12, None),
        (-3.848, 0.149, 1.7725),
        (10.203, 0.298, 1.80518),
        (-35.312, d15, None),  # 15
        (32.839, 0.148, 1.60311),
        (-6.236, 0.014, None),
        (4.831, 0.418, 1.60311),
        (272.264, 0.149, None),
        (0.0, 1.642, 1.51633),  # 20
        (0.0, 0.925, None),
        (5.295, 0.462, 1.60311),
        (-12.181, 0.022, None),
        (4.013, 0.418, 1.60311),
        (51.757, 0.208, None),  # 25
        (-3.917, 0.164, 1.80518),
        (8.885, 1.578, None),
        (-19.065, 0.447, 1.713),
        (-2.763, 0.022, None),
        (2.927, 0.477, 1.63636),  # 30
        (-3.804, 0.026, None),
        (-3.254, 0.149, 1.80518),
        (7.613, 0.194, None),
        (0.0, 1.015, 1.63854),
        (0.0, d35, None),  # 35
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
