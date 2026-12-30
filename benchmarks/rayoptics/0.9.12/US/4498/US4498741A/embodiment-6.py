"""Zoom lens, 18 elements, 36.104 to 102.939 mm, f/3.5 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22, d30
    1: (2.0, 21.942, 2.0, 7.7, 59.06),
    2: (20.739, 13.479, 4.2, 5.5, 62.344),
    3: (35.943, 4.5, 7.0, 2.7, 65.703),
}


def rows(d5, d12, d17, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (182.98, 2.0, 1.80518),  # 1
        (78.165, 7.0, 1.62299),
        (-298.992, 0.2, None),
        (50.294, 5.0, 1.62299),
        (84.902, d5, None),  # 5
        (259.037, 1.2, 1.713),
        (18.729, 6.3, None),
        (-107.291, 2.5, 1.80518),
        (-41.214, 1.0, 1.7725),
        (93.742, 0.2, None),  # 10
        (30.285, 3.0, 1.80518),
        (48.098, d12, None),
        (68.554, 4.75, 1.58913),
        (-19.405, 1.0, 1.80518),
        (-31.374, 0.2, None),  # 15
        (25.09, 3.4, 1.58913),
        (59.894, d17, None),
        (141.604, 4.0, 1.71736),
        (-17.954, 1.0, 1.7725),
        (45.679, 2.0, None),  # 20
        (-33.608, 1.0, 1.713),
        (205.992, d22, None),
        (-121.883, 5.0, 1.713),
        (-16.36, 1.0, 1.80518),
        (-26.104, 0.2, None),  # 25
        (-95.437, 1.0, 1.8061),
        (27.014, 7.5, 1.59183),
        (-49.27, 0.2, None),
        (45.071, 4.3, 1.58913),
        (258.896, d30, None),  # 30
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
out["fg2"] = focal_length(build(table[5:12]))
out["fg3"] = focal_length(build(table[12:17]))
out["fg5"] = focal_length(build(table[22:30]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
