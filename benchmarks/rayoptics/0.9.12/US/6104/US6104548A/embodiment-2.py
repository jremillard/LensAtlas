"""Zoom lens, 9 elements, 1 to 2.92 mm, f/2.3 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d8, d9, d17, d19
    1: (0.2, 1.59, 1.44, 0.59, 0.5777275),
    2: (1.46, 0.33, 0.67, 1.36, 0.5847784),
    3: (1.5, 0.3, 0.28, 1.75, 0.5795594),
}


def rows(d2, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (3.578, 0.47, 1.51633),  # 1
        (21.337, d2, None),
        (3.688, 0.2, 1.83481),
        (1.006, 0.34, None),
        (-4.683, 0.16, 1.83481),  # 5
        (2.112, 0.18, None),
        (2.046, 0.39, 1.69895),
        (-7.857, d8, None),
        (0.0, d9, None),
        (6.793, 0.29, 1.834),  # 10
        (-6.793, 0.03, None),
        (1.171, 0.41, 1.72),
        (13.242, 0.04, None),
        (-9.959, 0.43, 1.84666),
        (0.976, 0.11, None),  # 15
        (3.088, 0.33, 1.83481),
        (-3.088, d17, None),
        (0.0, 0.98, 1.51633),
        (0.0, d19, None),  # 19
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
out["fg1"] = focal_length(build(table[0:2]))
out["fg2"] = focal_length(build(table[2:8]))
out["fg3"] = focal_length(build(table[9:17]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
