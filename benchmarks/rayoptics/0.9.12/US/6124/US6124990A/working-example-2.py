"""Macro lens, 12 elements, 13.875 to 71.709 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.69  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d22
    1: (1e10, 3.35064, 0.25316, 9.883),
    2: (34.6955, 1.78035, 9.67493, 9.883433),
    3: (21.5388, 1.51596, 18.76677, 9.883699),
}


def rows(d6, d12, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (17.9194, 0.765, 1.7725),  # 1
        (-609.8928, 0.735, None),
        (7.1776, 0.825, 1.7725),
        (7.0257, 0.5925, None),
        (6.3855, 0.795, 1.84666),  # 5
        (4.8104, d6, None),
        (0.0, 1.2, None),
        (-5.3512, 0.9, 1.69895),
        (17.4473, 1.4, 1.8061),
        (-8.9946, 0.075, None),  # 10
        (226.0368, 0.9, 1.7725),
        (-11.4182, d12, None),
        (-32.15, 0.5, 1.6516),
        (23.9761, 0.5, None),
        (-13.3858, 0.5, 1.72),  # 15
        (21.0, 0.7, 1.84666),
        (23.8358, 0.75, None),
        (-152.5408, 0.75, 1.84666),
        (18.0503, 1.8, 1.7859),
        (-10.4551, 0.075, None),  # 20
        (12.7879, 1.62, 1.713),
        (-65.1968, d22, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:6]))
out["fg2"] = focal_length(build(table[7:12]))
out["fgL"] = focal_length(build(table[12:22]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
