"""Zoom projection lens, 11 elements, 15.9 to 25.44 mm, f/2.6 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d21, d24
    1: (20.33, 25.0, 0.1249227),
    2: (2.9, 33.68, 0.1499763),
}


def rows(d8, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (59.35138, 6.61506, 1.487489),  # 1
        (389.1105, 0.1, None),
        (33.00573, 1.4, 1.834807),
        (16.68746, 7.522747, None),
        (8414.742, 1.4, 1.834807),  # 5
        (22.17334, 7.227141, None),
        (29.10951, 3.224321, 1.805181),
        (61.82606, d8, None),
        (134.7065, 2.945785, 1.834807),
        (-48.1397, 0.1, None),  # 10
        (22.05425, 2.349194, 1.834),
        (36.56741, 3.343024, None),
        (-27.681, 5.910529, 1.71736),
        (-42.0079, 1.651311, None),
        (33.66178, 2.385555, 1.66672),  # 15
        (-33.6618, 1.4, 1.846663),
        (21.55219, 1.003401, None),
        (-110.303, 1.78602, 1.834807),
        (-36.7997, 0.1, None),
        (-992.391, 2.042137, 1.834807),  # 20
        (-34.8115, d21, None),
        (0.0, 1.05, 1.5068),
        (0.0, 1.11, None),
        (0.0, d24, None),  # 24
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
out["f_1_8"] = focal_length(build(table[0:8]))
out["f_9_21"] = focal_length(build(table[8:21]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
