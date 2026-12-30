"""Zoom telescope or binocular, 6.0 to 11.8 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d14
    1: (12.35, 9.55, 12.51),
    2: (5.78, 21.55, 7.07),
    3: (2.75, 30.82, 0.84),
}


def rows(d7, d9, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (64.573, 5.24, 1.51633),  # 1
        (-33.768, 1.52, 1.62004),
        (-95.352, 28.57, None),
        (0.0, 32.38, 1.56883),
        (0.0, 1.91, None),  # 5
        (0.0, 28.57, 1.56883),
        (0.0, d7, None),
        (-160.979, 1.24, 1.492),
        (14.802, d9, None),
        (-63.592, 1.24, 1.80518),  # 10
        (14.263, 6.57, 1.713),
        (-17.104, 0.38, None),
        (50.774, 3.52, 1.492),
        (-27.452, d14, None),
        (24.422, 2.67, 1.51633),  # 15
        (186.044, 10.0, None),  # 16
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
