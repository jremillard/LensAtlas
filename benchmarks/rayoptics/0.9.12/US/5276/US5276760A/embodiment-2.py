"""Zoom lens, 14 elements, 2.829 to 45.54 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.14  # no value depends on it
DISTANCE = 0.42162  # of the object

POSITIONS = {  # d13, d16, d21, d32
    1: (3.348, 5.719, 11.077, 19.10221),
    2: (0.53, 12.703, 6.912, 19.08961),
    3: (2.566, 16.438, 1.14, 19.06944),
}


def rows(d13, d16, d21, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.0614, 1.51633),  # 1
        (0.0, 2.6111, None),
        (-5.0693, 0.5625, 1.78472),
        (9.3861, 2.1653, 1.53113),
        (-4.165, 0.1698, None),  # 5
        (246.5711, 1.0826, 1.713),
        (-9.5548, 0.1592, None),
        (5.3283, 1.4117, 1.713),
        (8.3384, 0.1061, None),
        (3.8773, 1.3692, 1.713),  # 10
        (10.5833, 0.5944, 1.5927),
        (2.3585, 3.4177, None),
        (0.0, d13, None),
        (15.4576, 3.1264, 1.48749),
        (-18.3761, 2.1018, 1.5927),  # 15
        (0.0, d16, None),
        (171.6296, 2.1228, 1.834),
        (-6.2371, 1.0614, 1.6968),
        (9.2109, 1.2737, None),
        (-5.0872, 1.2206, 1.6968),  # 20
        (-8.7247, d21, None),
        (50.5648, 1.5585, 1.6968),
        (-16.9216, 0.2123, None),
        (14.8884, 3.5324, 1.6968),
        (-11.1969, 3.738, 1.834),  # 25
        (16.0921, 5.2997, None),
        (0.0, 17.5027, 1.54869),
        (0.0, 0.1061, None),
        (0.0, 1.0614, 1.52287),
        (0.0, 0.1061, None),  # 30
        (0.0, 1.5921, 1.51633),
        (0.0, d32, None),  # 32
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_III"] = focal_length(build(table[16:21]))
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
