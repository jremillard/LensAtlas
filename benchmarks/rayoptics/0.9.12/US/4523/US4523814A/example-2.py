"""Zoom lens, 16 elements, 28.801 to 132.316 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17, d31
    1: (1.2, 19.21, 17.82, 37.161331),
    2: (14.85, 11.91, 9.58, 49.648793),
    3: (31.88, 5.27, 2.42, 65.673063),
    4: (42.18, 3.2, 0.8, 58.727415),
}


def rows(d6, d13, d17, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (270.359, 2.0, 1.80518),  # 1
        (66.762, 1.4, None),
        (68.597, 9.39, 1.72916),
        (-1277.45, 0.15, None),
        (66.3, 6.0, 1.816),  # 5
        (218.7, d6, None),
        (242.198, 1.2, 1.883),
        (18.768, 5.7, None),
        (-117.78, 1.3, 1.83481),
        (50.845, 0.1, None),  # 10
        (28.598, 7.41, 1.80518),
        (-28.598, 1.2, 1.883),
        (79.199, d13, None),
        (27.3, 2.0, 1.80518),
        (23.37, 2.0, None),  # 15
        (35.0, 3.3, 1.7725),
        (349.704, d17, None),
        (29.989, 4.5, 1.618),
        (6450.0, 2.69, None),
        (-31.514, 1.2, 1.80518),  # 20
        (-226.05, 0.2, None),
        (34.871, 8.8, 1.56873),
        (-54.3, 0.3, None),
        (118.902, 1.3, 1.83481),
        (25.97, 2.3, None),  # 25
        (39.9, 4.88, 1.48749),
        (-59.8, 0.2, None),
        (136.11, 5.06, 1.6727),
        (-37.2, 4.42, None),
        (-19.6, 1.3, 1.883),  # 30
        (-65.243, d31, None),  # 31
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
