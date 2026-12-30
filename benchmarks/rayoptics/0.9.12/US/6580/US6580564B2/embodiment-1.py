"""Wide-angle zoom projection lens, 1.43 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d17, d21, d25
    1: (1e10, 0.125, 0.776, 0.94, 0.302, 0.215),
    2: (1e10, 0.125, 0.555, 0.769, 0.378, 0.53),
    3: (1e10, 0.125, 0.346, 0.51, 0.499, 0.879),
    4: (44.52, 0.07, 0.824, 0.94, 0.302, 0.215),
    5: (44.52, 0.07, 0.603, 0.769, 0.378, 0.53),
    6: (44.52, 0.07, 0.393, 0.51, 0.499, 0.879),
}


def rows(d8, d10, d17, d21, d25):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (2.872, 0.373, 1.713),  # 1
        (7.727, 0.008, None),
        (2.331, 0.129, 1.7725),
        (1.18, 0.331, None),
        (3.203, 0.106, 1.713),  # 5
        (1.232, 0.451, None),
        (-2.26, 0.1, 1.48749),
        (-2.089, d8, None),
        (-2.522, 0.099, 1.497),
        (4.434, d10, None),  # 10
        (-2.649, 0.084, 1.84666),
        (8.792, 0.208, 1.8042),
        (-2.667, 0.006, None),
        (-91.047, 0.129, 1.80518),
        (-3.869, 0.006, None),  # 15
        (2.917, 0.228, 1.80518),
        (15.061, d17, None),
        (1.416, 0.069, 1.80518),
        (1.108, 0.079, None),
        (1.202, 0.383, 1.51823),  # 20
        (-4.805, d21, None),
        (14.914, 0.048, 1.80518),
        (1.255, 0.074, None),
        (3.641, 0.125, 1.8061),
        (-5.57, d25, None),  # 25
        (-1.16, 0.088, 1.80518),
        (13.72, 0.279, 1.48749),
        (-1.499, 0.006, None),
        (6.854, 0.264, 1.713),
        (-2.454, 0.006, None),  # 30
        (3.405, 0.184, 1.84666),
        (-478.767, 0.396, None),
        (0.0, 1.344, 1.51633),
        (0.0, 0.03832919, None),  # 34
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
