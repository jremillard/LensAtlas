"""Zoom lens, 9 elements, 1 to 3.98 mm, f/2.3 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d8, d9, d17, d19
    1: (0.24, 2.68, 2.2, 0.71, 0.682912),
    2: (2.58, 0.34, 0.95, 1.96, 0.6673211),
    3: (2.54, 0.38, 0.31, 2.61, 0.6480661),
}


def rows(d2, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (5.381, 0.99, 1.51633),  # 1
        (39.933, d2, None),
        (3.995, 0.24, 1.7725),
        (1.317, 0.73, None),
        (-6.892, 0.19, 1.804),  # 5
        (2.434, 0.23, None),
        (2.412, 0.53, 1.69895),
        (47.272, d8, None),
        (0.0, d9, None),
        (7.011, 0.32, 1.804),  # 10
        (-7.011, 0.04, None),
        (1.44, 0.62, 1.6968),
        (5.617, 0.08, None),
        (-9.201, 0.24, 1.84666),
        (1.364, 0.14, None),  # 15
        (5.547, 0.55, 1.834),
        (-2.806, d17, None),
        (0.0, 1.19, 1.51633),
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
