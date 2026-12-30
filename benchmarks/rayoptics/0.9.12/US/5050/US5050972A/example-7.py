"""Zoom lens, 16 elements, 1 to 9.38 mm, f/1.25 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d32
    1: (0.164, 4.387, 0.352, 0.5587055),
    2: (4.3, 0.39, 0.213, 0.5615984),
}


def rows(d5, d10, d13, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (14.793, 0.284, 1.80518),  # 1
        (5.846, 1.056, 1.60311),
        (-15.311, 0.022, None),
        (4.891, 0.556, 1.6968),
        (10.825, d5, None),  # 5
        (16.38, 0.125, 1.834),
        (1.876, 0.537, None),
        (-2.246, 0.102, 1.71299),
        (2.247, 0.397, 1.84666),
        (-18.91, d10, None),  # 10
        (-3.676, 0.136, 1.71999),
        (4.372, 0.295, 1.80518),
        (63.754, d13, None),
        (7.323, 0.636, 1.60311),
        (-3.863, 0.113, None),  # 15
        (0.0, 0.227, None),
        (7.919, 0.397, 1.58913),
        (-22.634, 0.017, None),
        (4.33, 0.511, 1.58913),
        (-16.765, 0.255, None),  # 20
        (-3.574, 0.17, 1.84666),
        (15.571, 0.17, None),
        (2.559, 0.715, 1.60311),
        (-24.275, 1.232, None),
        (-304.805, 0.102, 1.7495),  # 25
        (1.647, 0.147, None),
        (4.933, 0.295, 1.62299),
        (-3.808, 0.017, None),
        (2.009, 0.363, 1.59551),
        (34.483, 0.568, None),  # 30
        (0.0, 0.681, 1.51633),
        (0.0, d32, None),  # 32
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
