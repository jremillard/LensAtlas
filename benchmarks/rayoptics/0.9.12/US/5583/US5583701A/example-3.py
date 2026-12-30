"""Zoom lens, 17 elements, 35.601 to 79.05 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d23, d29, d33
    1: (1.279, 12.538, 12.471, 0.917, 47.557212),
    2: (9.058, 6.229, 5.628, 16.51, 47.556794),
    3: (16.445, 1.136, 1.109, 28.783, 47.557198),
}


def rows(d5, d14, d23, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (218.557, 2.5422, 1.80518),  # 1
        (84.1572, 6.7382, 1.6968),
        (-230.5255, 0.0918, None),
        (37.3048, 4.9232, 1.497),
        (82.9354, d5, None),  # 5
        (62.92, 1.4993, 1.835),
        (20.0449, 4.2085, None),
        (225.7844, 1.7232, 1.6935),
        (31.4396, 2.6638, 1.84666),
        (74.5326, 3.42, None),  # 10
        (-27.1285, 1.6891, 1.713),
        (353.863, 0.1089, None),
        (76.6478, 2.5639, 1.80518),
        (-173.3464, d14, None),
        (0.0, 1.2772, None),  # 15
        (433.6572, 2.389, 1.835),
        (-71.0382, 0.1086, None),
        (116.1507, 2.6843, 1.816),
        (-170.0833, 3.0544, None),
        (-30.9104, 1.775, 1.7552),  # 20
        (-95.5078, 0.1162, None),
        (-112.6316, 1.9464, 1.72916),
        (-61.4769, d23, None),
        (73.1082, 3.9188, 1.81554),
        (-84.3937, 1.7591, None),  # 25
        (-207.4139, 2.7455, 1.80518),
        (44.7671, 2.4011, None),
        (399.8591, 3.8987, 1.72),
        (-57.7058, d29, None),
        (233.4767, 4.6768, 1.744),  # 30
        (-65.6745, 1.9648, None),
        (-41.3567, 1.9029, 1.80518),
        (-64.0681, d33, None),  # 33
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
