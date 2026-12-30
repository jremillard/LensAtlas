"""Zoom lens, 11 elements, -20.409 to 9.3148 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.45  # no value depends on it
DISTANCE = 0.3688  # of the object

POSITIONS = {  # d12, d15, d18, d29
    1: (3.968, 2.19, 17.456, 0.8923613),
    2: (0.714, 10.848, 12.052, 0.8910202),
    3: (4.05, 16.246, 3.318, 0.8860197),
}


def rows(d12, d15, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6146, 1.51633),  # 1
        (0.0, 1.524, None),
        (-74.6155, 1.2293, 1.51823),
        (-4.0566, 0.3811, None),
        (7.0093, 1.3522, 1.6223),  # 5
        (-7.0093, 0.6761, None),
        (-8.8766, 1.0941, 1.74),
        (2.9552, 2.2373, 1.53256),
        (-11.8071, 2.9134, None),
        (-23.0488, 1.8193, 1.53256),  # 10
        (-6.8864, 0.6023, None),
        (0.0, d12, None),
        (19.9781, 4.7819, 1.51633),
        (-19.9781, 2.4585, 1.5927),
        (0.0, d15, None),  # 15
        (-66.817, 1.2293, 1.6968),
        (5.0867, 1.8439, 1.834),
        (9.5182, d18, None),
        (47.2753, 3.0732, 1.6968),
        (-7.0683, 1.2293, 1.834),  # 20
        (-15.1938, 6.8839, None),
        (0.0, 21.5121, 1.54869),
        (0.0, 0.7376, None),
        (0.0, 1.9668, 1.514),
        (0.0, 0.0615, None),  # 25
        (0.0, 1.2293, 1.52287),
        (0.0, 13.1827, None),
        (0.0, 0.4917, 1.51633),
        (0.0, d29, None),  # 29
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
out["f_III"] = focal_length(build(table[15:18]))
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
