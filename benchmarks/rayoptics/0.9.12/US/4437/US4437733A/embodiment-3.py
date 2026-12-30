"""Zoom lens, 14 elements, 11 to 88 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.56  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (0.89, 41.97, 2.11, 11.43),
    2: (25.76, 13.27, 5.93, 11.43),
    3: (39.85, 3.26, 1.86, 11.43),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (87.62, 1.3, 1.80518),  # 1
        (47.0, 10.3, 1.6516),
        (-401.7, 0.1, None),
        (49.64, 5.4, 1.5168),
        (129.551, d5, None),  # 5
        (89.89, 1.0, 1.713),
        (15.41, 5.8, None),
        (-20.4, 1.0, 1.58913),
        (18.05, 3.9, 1.71736),
        (-298.366, d10, None),  # 10
        (-23.88, 1.0, 1.60311),
        (-227.227, d12, None),
        (-158.642, 3.2, 1.713),
        (-29.277, 0.1, None),
        (61.016, 5.9, 1.58913),  # 15
        (-22.4, 1.0, 1.80518),
        (-50.736, 0.3, None),
        (0.0, 10.0, 1.57501),
        (0.0, 4.0, None),
        (40.658, 2.5, 1.74443),  # 20
        (103.601, 29.7, None),
        (16.288, 1.0, 1.7552),
        (8.967, 6.0, 1.56883),
        (-1564.799, d24, None),  # 24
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
out["fg2"] = focal_length(build(table[5:10]))
out["fg3"] = focal_length(build(table[10:12]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
