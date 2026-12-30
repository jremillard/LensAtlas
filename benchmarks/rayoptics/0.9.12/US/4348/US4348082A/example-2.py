"""Zoom lens, 13 elements, 36 to 97 mm, f/3.2 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d24
    1: (2.84, 24.1, 53.44),
    2: (16.85, 10.09, 66.25),
    3: (23.04, 3.9, 72.51),
}


def rows(d5, d11, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (82.985, 2.0, 1.80518),  # 1
        (44.35, 10.91, 1.6968),
        (-1099.062, 0.22, None),
        (74.549, 3.35, 1.6968),
        (139.314, d5, None),  # 5
        (144.04, 1.45, 1.83481),
        (26.694, 4.8, None),
        (-48.775, 1.39, 1.6968),
        (20.637, 1.99, None),
        (25.473, 3.0, 1.80518),  # 10
        (153.914, d11, None),
        (-72.765, 2.21, 1.51454),
        (-45.529, 0.28, None),
        (162.963, 2.42, 1.60342),
        (-76.128, 0.1, None),  # 15
        (23.129, 3.58, 1.8061),
        (241.235, 1.41, None),
        (-92.314, 2.0, 1.80518),
        (33.456, 5.23, None),
        (166.725, 1.2, 1.8061),  # 20
        (20.127, 5.57, 1.51633),
        (-27.874, 0.27, None),
        (-76.278, 2.35, 1.64),
        (-51.349, d24, None),  # 24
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
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:11]))
out["f_g3"] = focal_length(build(table[11:24]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
