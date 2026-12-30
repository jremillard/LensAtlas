"""Zoom telescope, angular magnification 5.92 to 11.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d14
    1: (23.27, 7.03, 12.28),
    2: (14.41, 21.13, 7.04),
    3: (10.3, 31.71, 0.57),
}


def rows(d7, d9, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (63.811, 4.79, 1.51633),  # 1
        (-38.439, 1.31, 1.62004),
        (-117.465, 23.76, None),
        (0.0, 33.26, 1.56883),
        (0.0, 1.58, None),  # 5
        (0.0, 30.09, 1.56883),
        (0.0, d7, None),
        (-70.48, 1.31, 1.51633),
        (26.398, d9, None),
        (-322.719, 1.31, 1.80518),  # 10
        (11.419, 5.82, 1.713),
        (-23.749, 0.17, None),
        (55.56, 3.72, 1.51633),
        (-21.238, d14, None),
        (35.161, 2.56, 1.51633),  # 15
        (-54.737, 0.0, None),  # 16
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
out["f0_1"] = focal_length(build(table[0:9]))
out["fe_1"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[2])
out["f0_2"] = focal_length(build(table[0:9]))
out["fe_2"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[3])
out["f0_3"] = focal_length(build(table[0:9]))
out["fe_3"] = focal_length(build(table[9:16]))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
