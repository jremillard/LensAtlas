"""Zoom lens, 18 elements, 35.093 to 104.993 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d28, d30
    1: (2.0, 24.651, 10.967, 0.2, 37.00996),
    2: (18.59, 15.094, 3.034, 7.233, 37.01411),
    3: (32.617, 3.0, 2.0, 9.168, 37.01653),
}


def rows(d5, d12, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (132.46, 2.0, 1.80518),  # 1
        (62.879, 8.0, 1.62299),
        (1225.753, 0.2, None),
        (47.762, 6.5, 1.6968),
        (125.777, d5, None),  # 5
        (244.168, 1.2, 1.816),
        (18.416, 6.55, None),
        (-44.997, 2.3, 1.80518),
        (-30.179, 1.2, 1.816),
        (257.32, 0.2, None),  # 10
        (44.107, 2.5, 1.80518),
        (-10693.06, d12, None),
        (54.186, 4.5, 1.62299),
        (-21.736, 1.0, 1.80518),
        (-49.065, 0.2, None),  # 15
        (30.704, 3.0, 1.6968),
        (-119.983, 3.13, None),
        (-408.511, 2.5, 1.80518),
        (-30.544, 1.2, 1.816),
        (352.213, 2.6, None),  # 20
        (-38.525, 1.0, 1.7859),
        (36.959, d22, None),
        (-63.042, 3.0, 1.713),
        (-24.461, 1.0, 1.80518),
        (-30.822, 0.2, None),  # 25
        (155.475, 1.0, 1.834),
        (25.073, 6.5, 1.51633),
        (-42.383, d28, None),
        (34.121, 7.0, 1.51633),
        (45.516, d30, None),  # 30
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
