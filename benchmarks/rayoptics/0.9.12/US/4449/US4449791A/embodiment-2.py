"""Copying zoom lens, 13 elements, 32.039 to 91.988 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d13, d24
    1: (349.47127, 1.716, 36.947, 43.01462),
    2: (345.35308, 12.516, 26.147, 48.52245),
    3: (333.20349, 24.516, 14.147, 58.42838),
    4: (316.31377, 35.516, 3.147, 75.75077),
}


def rows(d5, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (98.265, 2.0, 1.80518),  # 1
        (56.371, 7.0, 1.67025),
        (294.111, 0.1, None),
        (50.95, 4.3, 1.713),
        (86.42, d5, None),  # 5
        (51.013, 1.0, 1.744),
        (16.136, 4.6, None),
        (-64.087, 2.75, 1.71736),
        (-32.942, 1.4, None),
        (-31.525, 1.0, 1.6223),  # 10
        (56.459, 1.2, None),
        (28.476, 3.2, 1.71736),
        (109.727, d13, None),
        (34.938, 2.6, 1.62041),
        (-38.235, 0.9, 1.80518),  # 15
        (-97.81, 0.1, None),
        (17.003, 3.0, 1.56384),
        (37.067, 4.0, None),
        (294.676, 3.8, 1.78797),
        (15.549, 3.3, None),  # 20
        (348.425, 1.8, 1.49782),
        (-34.381, 0.1, None),
        (23.524, 2.7, 1.49782),
        (62.146, d24, None),  # 24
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
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:13]))
out["fg3"] = focal_length(build(table[13:24]))
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
