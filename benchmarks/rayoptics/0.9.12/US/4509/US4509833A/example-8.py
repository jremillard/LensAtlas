"""Zoom lens, 14 elements, 100 to 238.6 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d21, d26
    1: (149.2, 3.63, 112.963684),
    2: (24.94, 15.49, 160.423361),
    3: (1.47, 20.73, 181.397161),
}


def rows(d10, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (676.24, 23.38, 1.60311),  # 1
        (-3248.28, 0.45, None),
        (357.98, 6.9, 1.804),
        (83.46, 30.61, None),
        (998.39, 15.33, 1.63636),  # 5
        (-257.53, 2.94, None),
        (-223.5, 5.88, 1.816),
        (760.69, 0.49, None),
        (125.71, 10.64, 1.80518),
        (200.06, d10, None),  # 10
        (141.8, 7.7, 1.7725),
        (1040.33, 7.66, None),
        (96.55, 15.58, 1.713),
        (281.88, 0.45, None),
        (88.85, 11.0, 1.66672),  # 15
        (180.27, 4.03, None),
        (2233.13, 6.55, 1.7552),
        (-348.46, 6.18, 1.84666),
        (58.73, 7.92, None),
        (361.2, 10.41, 1.7495),  # 20
        (-143.41, d21, None),
        (-282.08, 9.04, 1.60342),
        (1122.3, 3.45, 1.79952),
        (260.65, 3.73, None),
        (301.09, 8.29, 1.6398),  # 25
        (-417.03, d26, None),  # 26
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
