"""Zoom lens, 7 elements, 28.5 to 58.8 mm, f/3.3 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d18
    1: (21.9458, 37.32219),
    2: (8.86408, 47.10895),
    3: (0.97352, 59.28804),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.6, None),  # 1
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),
        (25.5, 1.5, 1.80384),
        (14.3512, 6.5, None),  # 5
        (-132.5599, 1.5, 1.796681),
        (39.6362, 1.0, None),
        (25.4667, 3.5, 1.804581),
        (98.0332, d9, None),
        (23.956, 2.5, 1.61272),  # 10
        (-129.8146, 1.0, None),
        (0.0, 0.7, None),
        (15.9243, 4.276, 1.65844),
        (106.6488, 1.0, None),
        (-56.7662, 1.2, 1.7552),  # 15
        (13.713, 1.7, None),
        (-182.3408, 2.5, 1.60342),
        (-20.1835, d18, None),  # 18
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[3:9]))
out["fg2"] = focal_length(build(table[9:18]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
