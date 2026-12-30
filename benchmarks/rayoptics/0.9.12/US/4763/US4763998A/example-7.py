"""Zoom lens, 13 elements, 8.3 to 45.84 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d26
    1: (2.114, 22.838, 13.701, 3.8, 4.135492),
    2: (20.039, 4.914, 1.068, 16.433, 4.137835),
}


def rows(d5, d10, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (126.02, 1.6, 1.80518),  # 1
        (41.71, 5.5, 1.60311),
        (-82.7, 0.15, None),
        (26.94, 2.8, 1.62299),
        (52.37, d5, None),  # 5
        (-126.0, 1.0, 1.7725),
        (16.21, 2.88, None),
        (-24.86, 1.0, 1.6968),
        (16.83, 3.5, 1.84666),
        (886.33, d10, None),  # 10
        (0.0, d11, None),
        (101.08, 3.2, 1.713),
        (-32.81, 0.15, None),
        (32.19, 4.6, 1.6968),
        (-24.48, 1.0, 1.84666),  # 15
        (-280.56, d16, None),
        (-18.73, 1.0, 1.60311),
        (339.07, 7.01, None),
        (62.92, 4.3, 1.6968),
        (-26.84, 0.15, None),  # 20
        (19.5, 1.0, 1.84666),
        (11.89, 1.41, None),
        (18.74, 4.3, 1.713),
        (-91.08, 5.0, None),
        (0.0, 5.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
