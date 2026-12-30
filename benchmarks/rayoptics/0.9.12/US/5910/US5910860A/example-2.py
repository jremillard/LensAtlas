"""Zoom lens, 11 elements, 6 to 12 mm, f/2.8 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d9, d21, d23
    1: (12.17, 7.39, 2.22, 0.01886613),
    2: (5.34, 5.41, 4.2, 0.02004508),
    3: (1.95, 2.64, 6.97, 0.02074389),
}


def rows(d8, d9, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (18.252, 4.2, 1.48749),  # 1
        (-500.886, 0.64, None),
        (32.822, 1.0, 1.816),
        (6.249, 3.0, None),
        (-36.462, 0.9, 1.7725),  # 5
        (31.77, 1.0, None),
        (13.171, 2.2, 1.84666),
        (34.834, d8, None),
        (0.0, d9, None),
        (15.065, 2.13, 1.804),  # 10
        (-27.6, 0.1, None),
        (10.698, 2.08, 1.618),
        (-63.439, 0.23, None),
        (-21.324, 0.9, 1.80518),
        (16.011, 3.09, None),  # 15
        (13.27, 0.9, 1.84666),
        (7.193, 1.57, None),
        (35.053, 2.0, 1.816),
        (-31.74, 0.32, None),
        (11.075, 1.95, 1.7725),  # 20
        (18.01, d21, None),
        (0.0, 5.0, 1.51633),
        (0.0, d23, None),  # 23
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:8]))
out["fg2"] = focal_length(build(table[9:21]))
out["fe1"] = focal_length(build(table[0:2]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["ex_1"] = None  # this program cannot calculate it
out["ex_2"] = None  # this program cannot calculate it
out["ex_3"] = None  # this program cannot calculate it
print(json.dumps(out))
