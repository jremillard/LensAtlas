"""Zoom projection lens, 11 elements, 15.9 to 25.44 mm, f/2.42 to 3.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d21, d24
    1: (20.33, 25.0, 0.1052017),
    2: (2.9, 33.679, 0.12615),
}


def rows(d8, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (62.13122, 6.61506, 1.496999),  # 1
        (416.8309, 0.1, None),
        (31.41843, 1.4, 1.834807),
        (16.35052, 7.522747, None),
        (-1595.621, 1.4, 1.834807),  # 5
        (22.45833, 7.227141, None),
        (29.05183, 3.224321, 1.805181),
        (61.69639, d8, None),
        (127.0945, 2.945785, 1.834807),
        (-49.31761, 0.1, None),  # 10
        (21.98249, 2.349194, 1.834),
        (36.48197, 3.343024, None),
        (-27.82465, 5.910529, 1.71736),
        (-42.33013, 1.651311, None),
        (34.3971, 2.385555, 1.66672),  # 15
        (-34.3971, 1.4, 1.846663),
        (21.61163, 1.003401, None),
        (-102.2005, 1.78602, 1.834807),
        (-35.74867, 0.1, None),
        (2181.171, 2.042137, 1.834807),  # 20
        (-36.47281, d21, None),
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
