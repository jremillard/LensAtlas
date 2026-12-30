"""Zoom lens, 11 elements, 9.76 to 28 mm, f/0.97 to 1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (30.413, 2.0, 0.8178156),
    2: (15.391, 9.922, 0.8175895),
    3: (2.4, 29.574, 0.8175569),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-3130.772, 1.2, 1.7725),  # 1
        (49.482, 1.7, None),
        (-88.511, 1.3, 1.7725),
        (26.144, 2.9, 1.84666),
        (118.108, d5, None),  # 5
        (128.44, 2.55, 1.7725),
        (-59.566, 0.1, None),
        (34.041, 1.2, 1.84666),
        (15.334, 5.45, 1.7725),
        (-748.738, d10, None),  # 10
        (0.0, 1.5, None),
        (10.871, 5.0, 1.7725),
        (11.372, 2.8, None),
        (-31.419, 1.5, 1.7552),
        (10.211, 2.4, None),  # 15
        (-2193.223, 2.15, 1.7725),
        (-16.893, 0.1, None),
        (14.766, 3.2, 1.7725),
        (-31.967, 3.0, None),
        (0.0, 4.8, 1.56883),  # 20
        (0.0, d21, None),  # 21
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
