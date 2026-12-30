"""Zoom lens, 7 elements, 28.5 to 58.8 mm, f/3.5 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d18
    1: (1e10, 21.91312, 38.221439),
    2: (1e10, 8.9667, 48.11201),
    3: (1e10, 1.15774, 60.42022),
    4: (374.035, 25.64369, 38.221439),
    5: (373.991, 12.69727, 48.11201),
    6: (373.991, 4.88831, 60.42022),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.6, None),  # 1
        (0.0, 2.0, 1.516806),
        (0.0, 1.0, None),
        (24.0425, 1.5, 1.80384),
        (14.4776, 6.5, None),  # 5
        (-493.4806, 1.5, 1.79631),
        (24.4045, 1.0, None),
        (21.5255, 3.5, 1.804581),
        (93.0678, d9, None),
        (0.0, 0.5, None),  # 10
        (36.5796, 2.5, 1.61272),
        (-83.1097, 0.1, None),
        (14.259, 5.3, 1.61272),
        (64.5858, 1.2, None),
        (-67.7805, 1.2, 1.7552),  # 15
        (13.9476, 1.7, None),
        (320.0662, 2.5, 1.60342),
        (-20.4228, d18, None),  # 18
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[3:9]))
out["fg2"] = focal_length(build(table[9:18]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
