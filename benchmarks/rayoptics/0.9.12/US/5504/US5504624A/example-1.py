"""Zoom telescope or binocular with separate dioptre setting, 5.9 to 11.6 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d12
    1: (12.2, 8.2, 14.96),
    2: (7.61, 18.72, 9.02),
    3: (5.51, 25.54, 4.3),
}


def rows(d7, d9, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (52.948, 4.63, 1.51633),  # 1
        (-34.372, 1.35, 1.62004),
        (-115.196, 25.05, None),
        (0.0, 28.64, 1.56883),
        (0.0, 1.68, None),  # 5
        (0.0, 28.64, 1.56883),
        (0.0, d7, None),
        (-46.072, 1.1, 1.51633),
        (18.902, d9, None),
        (49.608, 1.1, 1.80518),  # 10
        (9.04, 5.47, 1.713),
        (-14.836, d12, None),
        (17.088, 2.19, 1.51633),
        (-66.424, 10.0, None),  # 14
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
out["f_objective_1"] = focal_length(build(table[0:9]))
out["f_eyepiece_1"] = focal_length(build(table[9:14]))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:9]))
out["f_eyepiece_2"] = focal_length(build(table[9:14]))
table = rows(*POSITIONS[3])
out["f_objective_3"] = focal_length(build(table[0:9]))
out["f_eyepiece_3"] = focal_length(build(table[9:14]))
print(json.dumps(out))
