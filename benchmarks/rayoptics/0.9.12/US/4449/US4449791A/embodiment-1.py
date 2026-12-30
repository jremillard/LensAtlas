"""Zoom lens, 12 elements, 50 to 135 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23
    1: (2.495, 35.69, 66.409),
    2: (24.064, 13.347, 76.818),
    3: (33.615, 0.535, 81.427),
}


def rows(d5, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (533.59, 1.5, 1.8052),  # 1
        (84.07, 6.0, 1.67),
        (-377.89, 0.1, None),
        (64.57, 5.0, 1.717),
        (196.59, d5, None),  # 5
        (119.01, 1.1, 1.744),
        (26.94, 7.15, None),
        (-108.42, 3.1, 1.7234),
        (-35.11, 1.5, None),
        (-29.88, 1.15, 1.713),  # 10
        (50.31, 1.35, None),
        (42.32, 3.0, 1.795),
        (498.92, d13, None),
        (59.35, 2.3, 1.5891),
        (-2202.0, 0.2, None),  # 15
        (29.18, 3.45, 1.5112),
        (68.09, 0.2, None),
        (24.17, 3.8, 1.5168),
        (39.33, 5.4, None),
        (173.54, 1.85, 1.8052),  # 20
        (19.91, 6.0, None),
        (44.01, 4.1, 1.6127),
        (-62.2, d23, None),  # 23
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
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:13]))
out["fg3"] = focal_length(build(table[13:23]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
