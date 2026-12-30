"""Zoom lens, 15 elements, 1 to 5.955 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.039, 3.044, 0.421, 0.01943354),
    2: (1.986, 0.814, 0.704, 0.0204081),
    3: (2.817, 0.308, 0.379, 0.02280719),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (8.882, 0.235, 1.80518),  # 1
        (4.265, 0.881, 1.51633),
        (-14.528, 0.021, None),
        (3.995, 0.54, 1.60311),
        (23.002, d5, None),  # 5
        (13.164, 0.106, 1.7725),
        (1.731, 0.389, None),
        (-2.134, 0.097, 1.6968),
        (1.901, 0.283, 1.84666),
        (20.751, d10, None),  # 10
        (-2.459, 0.097, 1.6968),
        (-32.577, d12, None),
        (0.0, 0.115, None),
        (8.256, 0.487, 1.63854),
        (-2.426, 0.097, None),  # 15
        (3.351, 0.398, 1.60311),
        (-9.263, 0.18, None),
        (-2.525, 0.124, 1.84666),
        (-8.939, 0.013, None),
        (1.71, 0.531, 1.60311),  # 20
        (62.96, 0.892, None),
        (-13.343, 0.08, 1.834),
        (1.093, 0.164, None),
        (7.299, 0.221, 1.51633),
        (-2.476, 0.013, None),  # 25
        (1.279, 0.389, 1.51633),
        (-7.689, 0.796, None),
        (0.0, 0.737, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
