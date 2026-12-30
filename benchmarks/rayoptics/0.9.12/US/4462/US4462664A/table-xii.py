"""Zoom lens, 14 elements, 51.5 to 195 mm, f/2.95 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d24
    1: (2.174, 39.191, 12.937, 38.96122),
    2: (12.738, 25.95, 8.055, 46.70071),
    3: (18.123, 12.813, 3.253, 59.65974),
    4: (22.25, 2.0, 0.5, 69.75457),
}


def rows(d5, d10, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (51.685, 2.0, 1.785),  # 1
        (35.419, 11.322, 1.487),
        (-300.792, 0.2, None),
        (70.392, 4.236, 1.487),
        (260.451, d5, None),  # 5
        (-218.893, 1.5, 1.773),
        (33.369, 5.032, None),
        (-50.332, 1.5, 1.697),
        (29.315, 5.544, 1.847),
        (372.944, d10, None),  # 10
        (278.949, 3.349, 1.785),
        (-112.134, 0.2, None),
        (37.648, 8.126, 1.487),
        (-46.741, 1.5, 1.785),
        (130.107, d15, None),  # 15
        (30.554, 5.344, 1.589),
        (161.993, 9.765, None),
        (53.104, 1.5, 1.805),
        (26.732, 0.998, None),
        (35.956, 4.621, 1.603),  # 20
        (-86.528, 10.0, None),
        (-20.688, 1.2, 1.773),
        (36.746, 6.262, 1.673),
        (-36.746, d24, None),  # 24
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
