"""Macro lens, 12 elements, 18.5 to 115.17 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.93  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d22
    1: (1e10, 4.5872, 0.12323, 13.947),
    2: (47.5203, 2.53692, 13.43017, 13.94679),
    3: (29.7697, 2.39567, 26.38398, 13.94655),
}


def rows(d6, d12, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (25.8971, 1.02, 1.7859),  # 1
        (-367.6468, 0.98, None),
        (10.1979, 1.1, 1.7859),
        (10.2311, 0.79, None),
        (9.3087, 1.06, 1.84666),  # 5
        (6.8374, d6, None),
        (0.0, 1.2, None),
        (-7.0009, 1.2, 1.69895),
        (29.0449, 1.74, 1.8061),
        (-11.9486, 0.1, None),  # 10
        (-1929.2922, 1.15, 1.7859),
        (-14.5691, d12, None),
        (-38.3183, 1.0, 1.6516),
        (129.8027, 0.55, None),
        (-17.8477, 1.0, 1.7725),  # 15
        (28.0, 1.1, 1.84666),
        (31.7811, 1.0, None),
        (-63.1429, 1.0, 1.84666),
        (29.1006, 2.4, 1.7859),
        (-13.9472, 0.1, None),  # 20
        (18.7845, 2.16, 1.6968),
        (-48.339, d22, None),  # 22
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
