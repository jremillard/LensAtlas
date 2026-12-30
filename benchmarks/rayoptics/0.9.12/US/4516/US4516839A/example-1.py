"""Zoom lens, 12 elements, 28.7 to 83 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d17, d20
    1: (59.086, 3.0, 9.322, 38.073452),
    2: (22.095, 5.763, 6.559, 49.637),
    3: (1.0, 10.823, 1.499, 62.893899),
}


def rows(d7, d12, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-1346.691, 4.0, 1.5168),  # 1
        (-175.382, 0.15, None),
        (518.632, 2.5, 1.80741),
        (28.654, 8.6, None),
        (193.102, 2.1, 1.5168),  # 5
        (27.382, 7.1, 1.80518),
        (78.34, d7, None),
        (39.131, 1.5, 1.80518),
        (20.79, 7.5, 1.67),
        (-76.684, 0.15, None),  # 10
        (30.675, 4.0, 1.67),
        (100.011, d12, None),
        (-183.42, 3.0, 1.7552),
        (-38.057, 1.3, 1.6968),
        (57.414, 1.8, None),  # 15
        (-410.268, 1.3, 1.60311),
        (69.57, d17, None),
        (188.113, 1.2, 1.807),
        (15.601, 6.0, 1.6),
        (-43.142, d20, None),  # 20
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
