"""Zoom lens, 15 elements, 76.12 to 291.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d23, d26
    1: (4.0, 31.3, 4.0, 23.8, 22.4, 41.502097),
    2: (33.38, 20.57, 14.73, 18.2, 17.35, 52.167598),
    3: (59.0, 2.0, 33.3, 21.6, 3.99, 62.099075),
}


def rows(d5, d10, d16, d18, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (104.82, 2.8, 1.80518),  # 1
        (65.22, 6.6, 1.51633),
        (1064.41, 0.2, None),
        (157.35, 4.6, 1.51633),
        (-339.86, d5, None),  # 5
        (-172.44, 1.5, 1.7725),
        (63.56, 4.9, None),
        (-34.89, 1.5, 1.51633),
        (78.96, 3.5, 1.84666),
        (-270.7, d10, None),  # 10
        (63.23, 4.4, 1.60311),
        (-77.78, 0.2, None),
        (57.33, 4.8, 1.48749),
        (-59.18, 1.5, 1.834),
        (210.5, 3.0, None),  # 15
        (0.0, d16, None),
        (-58.16, 2.5, 1.60311),
        (-77.22, d18, None),
        (177.2, 4.2, 1.60311),
        (-42.39, 1.5, 1.80518),  # 20
        (-88.25, 0.2, None),
        (56.85, 2.8, 1.51633),
        (218.49, d23, None),
        (-44.17, 1.5, 1.7725),
        (51.97, 3.3, 1.80518),  # 25
        (2229.01, d26, None),  # 26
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
