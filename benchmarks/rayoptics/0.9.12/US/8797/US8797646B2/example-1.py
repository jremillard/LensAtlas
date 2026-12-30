"""Spotting telescope for a camera with relay zoom, 500 to 1500 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d18, d23, d29
    1: (32.186, 67.89, 62.822),
    2: (14.905, 40.925, 107.071),
    3: (20.799, 16.396, 125.704),
}


def rows(d18, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (0.0, 4.5, 1.7335),  # 1
        (154.115, 12.0, 1.49782),
        (-333.0, 0.5, None),
        (150.348, 9.5, 1.49782),
        (0.0, 195.137, None),  # 5
        (-135.38, 4.0, 1.72825),
        (-43.874, 2.0, 1.62374),
        (90.1, 27.977, None),
        (99.35, 4.5, 1.51823),
        (-82.48, 2.0, 1.64769),  # 10
        (-310.75, 24.621, None),
        (0.0, 57.37, 1.5168),
        (0.0, 2.0, None),
        (0.0, 107.72, 1.5168),
        (0.0, 3.0, None),  # 15
        (0.0, 3.0, 1.5168),
        (0.0, 31.4, None),
        (0.0, d18, None),
        (0.0, 2.5, 1.69895),
        (75.816, 8.0, 1.62041),  # 20
        (-75.816, 0.5, None),
        (75.816, 5.0, 1.62041),
        (0.0, d23, None),
        (20.55, 3.2, 1.62041),
        (-45.85, 3.2, None),  # 25
        (-17.4, 1.6, 1.62004),
        (20.55, 5.4, None),
        (-112.2, 4.3, 1.6228),
        (-16.0, d29, None),  # 29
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
out["f1"] = focal_length(build(table[18:23]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["f2"] = None  # this program cannot calculate it
print(json.dumps(out))
