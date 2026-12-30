"""Reproduction lens, 6 elements, 168.48 mm, f/6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (3.942, 7.622, 8.909, 2.655, 485.2143),
    2: (1.018, 10.546, 10.546, 1.018, 356.1235),
    3: (2.655, 8.909, 7.622, 3.942, 227.0202),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-59.782, 3.309, 1.59551),  # 1
        (1897.085, d2, None),
        (161.802, 12.468, 1.67003),
        (-61.707, d4, None),
        (-42.215, 8.001, 1.78472),  # 5
        (-53.865, 0.503, None),
        (0.0, 0.503, None),
        (53.865, 8.001, 1.78472),
        (42.215, d9, None),
        (61.707, 12.468, 1.67003),  # 10
        (-161.802, d11, None),
        (-1897.085, 3.309, 1.59551),
        (59.782, d13, None),  # 13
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
