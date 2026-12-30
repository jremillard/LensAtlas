"""Zoom telescope or binocular, 6.1 to 11.9 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d14
    1: (14.31, 10.23, 13.37),
    2: (7.77, 22.23, 7.9),
    3: (4.61, 31.36, 1.93),
}


def rows(d7, d9, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (57.232, 4.99, 1.51633),  # 1
        (-36.823, 1.45, 1.62004),
        (-116.59, 25.89, None),
        (0.0, 29.93, 1.56883),
        (0.0, 1.81, None),  # 5
        (0.0, 29.93, 1.56883),
        (0.0, d7, None),
        (-41.54, 1.18, 1.51633),
        (26.168, d9, None),
        (55.235, 1.18, 1.80518),  # 10
        (10.857, 5.62, 1.713),
        (-22.194, 0.36, None),
        (145.117, 2.63, 1.51633),
        (-26.719, d14, None),
        (19.391, 2.36, 1.51633),  # 15
        (141.943, 10.0, None),  # 16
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
out["f_eyepiece_1"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:9]))
out["f_eyepiece_2"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[3])
out["f_objective_3"] = focal_length(build(table[0:9]))
out["f_eyepiece_3"] = focal_length(build(table[9:16]))
print(json.dumps(out))
