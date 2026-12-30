"""Zoom lens, 14 elements, 28.7 to 83 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d17, d23
    1: (49.231, 2.0, 17.664, 38.005116),
    2: (17.761, 8.231, 11.433, 44.234961),
    3: (1.5, 17.164, 2.5, 53.169738),
}


def rows(d7, d12, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 4.0, 1.5168),  # 1
        (-354.222, 0.15, None),
        (154.099, 2.5, 1.8075),
        (32.955, 9.2, None),
        (-378.87, 2.1, 1.5168),  # 5
        (29.449, 6.0, 1.80518),
        (59.444, d7, None),
        (55.928, 1.5, 1.80518),
        (23.99, 6.5, 1.6968),
        (-76.282, 0.15, None),  # 10
        (30.576, 3.5, 1.67),
        (140.085, d12, None),
        (-109.277, 2.5, 1.80518),
        (-33.822, 1.2, 1.6968),
        (55.8, 1.76, None),  # 15
        (298.534, 1.2, 1.6968),
        (65.044, d17, None),
        (50.887, 1.2, 1.8075),
        (19.53, 5.0, 1.60311),
        (-41.041, 0.12, None),  # 20
        (42.397, 4.8, 1.67),
        (-17.303, 1.5, 1.7425),
        (32.693, d23, None),  # 23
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
