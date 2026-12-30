"""Zoom lens, 10 elements, 100 to 198 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20
    1: (118.66, 146.234765),
    2: (51.84, 180.747452),
    3: (5.43, 228.104934),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (1060.363, 19.03, 1.6668),  # 1
        (-2827.419, 0.37, None),
        (322.581, 8.57, 1.72342),
        (85.14, 39.23, None),
        (2120.887, 14.92, 1.60323),  # 5
        (-285.242, 1.12, None),
        (-425.887, 6.69, 1.7725),
        (129.194, 13.35, None),
        (128.427, 19.56, 1.78472),
        (423.456, d10, None),  # 10
        (202.379, 11.96, 1.63854),
        (-1137.621, 7.69, None),
        (99.129, 15.43, 1.51633),
        (323.891, 0.39, None),
        (85.242, 20.16, 1.51633),  # 15
        (260.564, 8.47, None),
        (-795.847, 6.45, 1.80518),
        (66.641, 11.86, None),
        (237.198, 21.37, 1.60323),
        (-124.515, d20, None),  # 20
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
