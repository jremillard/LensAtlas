"""Zoom lens, 15 elements, 11.5 to 69 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.59  # no value depends on it

POSITIONS = {  # d5, d10, d12, d26
    1: (1.96, 32.71, 3.42, 16.54),
    2: (20.04, 12.06, 5.99, 16.54),
    3: (31.05, 4.0, 3.05, 16.54),
}


def rows(d5, d10, d12, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (82.283, 1.3, 1.80518),  # 1
        (41.208, 11.7, 1.713),
        (-395.394, 0.1, None),
        (42.755, 5.7, 1.5168),
        (92.175, d5, None),  # 5
        (122.416, 1.0, 1.74443),
        (15.859, 6.5, None),
        (-20.06, 1.0, 1.60311),
        (22.337, 3.5, 1.80518),
        (-6704.737, d10, None),  # 10
        (-21.619, 1.0, 1.60311),
        (-189.609, d12, None),
        (-42.947, 3.9, 1.713),
        (-22.593, 0.1, None),
        (158.92, 9.0, 1.56384),  # 15
        (-21.084, 1.0, 1.74),
        (-46.347, 0.2, None),
        (44.489, 3.8, 1.74),
        (362.562, 1.8, None),
        (0.0, 10.0, 1.57501),  # 20
        (0.0, 25.1, None),
        (144.303, 1.0, 1.74),
        (17.591, 6.0, 1.56384),
        (-52.016, 0.2, None),
        (19.77, 4.0, 1.5168),  # 25
        (136.874, d26, None),  # 26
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:10]))
out["fg3"] = focal_length(build(table[10:12]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
