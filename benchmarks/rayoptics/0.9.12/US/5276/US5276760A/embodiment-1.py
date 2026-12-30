"""Zoom lens, 11 elements, -112.213 to 12.534 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.19  # no value depends on it
DISTANCE = 0.37103  # of the object

POSITIONS = {  # d14, d17, d20, d32
    1: (2.998, 1.653, 13.171, 0.9340019),
    2: (0.543, 8.186, 9.094, 0.9219999),
    3: (3.061, 12.259, 2.503, 0.8954269),
}


def rows(d14, d17, d20, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.371, 1.51633),  # 1
        (0.0, 0.6957, None),
        (0.0, 0.5566, 1.51633),
        (0.0, 0.0557, None),
        (-56.3034, 0.9276, 1.51823),  # 5
        (-3.061, 0.2876, None),
        (5.2891, 1.0203, 1.6223),
        (-5.2891, 0.5102, None),
        (-6.6981, 0.8255, 1.74),
        (2.2299, 1.6882, 1.53256),  # 10
        (-8.9094, 2.1984, None),
        (-17.3922, 1.3728, 1.53256),
        (-5.1963, 0.4545, None),
        (0.0, d14, None),
        (15.0751, 3.6083, 1.51633),  # 15
        (-15.0751, 1.8552, 1.5927),
        (0.0, d17, None),
        (-50.4188, 0.9276, 1.6968),
        (3.8383, 1.3914, 1.834),
        (7.1823, d20, None),  # 20
        (18.8448, 2.7828, 1.6968),
        (-7.5607, 0.9276, 1.834),
        (-25.0522, 17.8838, None),
        (0.0, 1.8552, None),
        (0.0, 20.3141, 1.54869),  # 25
        (0.0, 0.0928, None),
        (0.0, 0.9276, 1.52287),
        (0.0, 5.4727, None),
        (0.0, 1.3914, 1.51633),
        (0.0, 10.1014, None),  # 30
        (0.0, 0.371, 1.51633),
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
out["f_III"] = focal_length(build(table[17:20]))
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
