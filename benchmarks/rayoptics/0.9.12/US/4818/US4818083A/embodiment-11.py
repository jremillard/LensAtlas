"""Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d16, d21, d25
    1: (1.0, 34.647, 25.673, 3.797, 6.741896),
    2: (20.518, 15.129, 22.821, 6.65, 6.74143),
    3: (34.647, 1.0, 26.471, 3.0, 6.742),
}


def rows(d6, d11, d16, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (194.2138, 1.5, 1.80518),  # 1
        (59.5678, 0.1, None),
        (61.2093, 7.3, 1.60311),
        (-184.1545, 0.15, None),
        (44.0378, 5.1, 1.6968),  # 5
        (151.5499, d6, None),
        (74.2547, 1.0, 1.7725),
        (17.1596, 6.9, None),
        (-22.7122, 1.0, 1.6779),
        (26.8421, 3.9, 1.84666),  # 10
        (-196.2969, d11, None),
        (88.2234, 3.8, 1.7725),
        (-48.8973, 1.3, None),
        (-27.5304, 1.2, 1.84666),
        (-42.9386, 1.5, None),  # 15
        (0.0, d16, None),
        (454.7542, 3.7, 1.6968),
        (-42.3595, 0.15, None),
        (31.6599, 6.6, 1.6968),
        (-31.5807, 1.2, 1.84666),  # 20
        (401.9241, d21, None),
        (0.0, 14.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 6.0, 1.51633),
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
