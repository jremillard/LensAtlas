"""Zoom lens for a projector, 12 elements, 33.21 to 43.14 mm, f/1.7 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17, d22, d26
    1: (13.91, 4.59, 8.43, 9.15, 0.8, 0.337),
    2: (7.37, 3.15, 10.1, 9.47, 6.8, 0.3348),
    3: (2.43, 1.57, 12.11, 9.23, 11.54, 0.3386),
}


def rows(d8, d12, d15, d17, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (208.88, 4.53, 1.62299),  # 1
        (-203.535, 0.19, None),
        (77.886, 2.2, 1.60311),
        (29.019, 10.28, None),
        (-51.129, 1.7, 1.51633),  # 5
        (72.055, 6.42, None),
        (155.18, 2.38, 1.834),
        (-460.59, d8, None),
        (91.883, 4.03, 1.834),
        (-70.037, 0.84, None),  # 10
        (-44.031, 1.3, 1.74077),
        (-373.716, d12, None),
        (49.461, 5.11, 1.713),
        (-89.177, 2.92, None),
        (0.0, d15, None),  # 15
        (44.404, 1.1, 1.51823),
        (23.468, d17, None),
        (-19.174, 1.5, 1.76182),
        (83.649, 9.55, 1.51633),
        (-26.279, 0.19, None),  # 20
        (-115.308, 4.86, 1.6968),
        (-38.499, d22, None),
        (62.358, 6.48, 1.7859),
        (-202.353, 15.0, None),
        (0.0, 32.0, 1.51633),  # 25
        (0.0, d26, None),  # 26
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
