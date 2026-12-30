"""Zoom lens, 13 elements, 1 to 5.563 mm, f/1.45 to 1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19, d27
    1: (0.1617, 2.1844, 1.1459, 0.827322),
    2: (1.452, 0.8941, 0.8664, 1.107172),
    3: (2.1853, 0.1608, 1.2197, 0.753909),
}


def rows(d5, d10, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (9.777, 0.1505, 1.80518),  # 1
        (3.521, 0.6129, 1.51633),
        (-6.819, 0.0161, None),
        (2.718, 0.3763, 1.65844),
        (8.507, d5, None),  # 5
        (-18.368, 0.086, 1.834),
        (1.176, 0.3011, None),
        (-1.536, 0.086, 1.60311),
        (1.536, 0.2796, 1.84666),
        (-11.91, d10, None),  # 10
        (4.133, 0.2151, 1.72342),
        (119.866, 0.1075, None),
        (0.0, 0.2151, None),
        (8.43, 0.3871, 1.72),
        (-2.127, 0.2492, None),  # 15
        (-1.501, 0.1075, 1.84666),
        (-6.31, 0.0161, None),
        (1.521, 0.2473, 1.65844),
        (1.896, d19, None),
        (3.908, 0.086, 1.84666),  # 20
        (1.717, 0.1559, None),
        (13.508, 0.3011, 1.51633),
        (-2.828, 0.0161, None),
        (1.998, 0.4409, 1.6968),
        (-5.565, 0.5376, None),  # 25
        (0.0, 0.6452, 1.51633),
        (0.0, d27, None),  # 27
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
