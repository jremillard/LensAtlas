"""Zoom lens, 10 elements, 28.8 to 44 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (19.379, 37.32326),
    2: (10.1427, 42.13533),
    3: (1.3672, 49.1201),
}


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (75.683, 3.5, 1.58913),  # 1
        (338.844, 0.1, None),
        (87.044, 1.6, 1.8061),
        (19.287, 7.52, None),
        (-346.012, 1.6, 1.63854),  # 5
        (50.38, 3.44, None),
        (33.891, 3.0, 1.80518),
        (91.382, d8, None),
        (84.091, 3.0, 1.7725),
        (-66.231, 2.03, None),  # 10
        (22.4, 2.9, 1.7725),
        (39.96, 1.51, None),
        (36.477, 2.4, 1.51633),
        (90.848, 2.0, None),
        (-61.633, 4.27, 1.84666),  # 15
        (22.259, 3.56, None),
        (-336.917, 2.6, 1.62045),
        (-34.268, 0.1, None),
        (-384.302, 3.16, 1.51633),
        (-27.879, d20, None),  # 20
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
out["f_a"] = focal_length(build(table[0:8]))
out["f_b"] = focal_length(build(table[8:20]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
