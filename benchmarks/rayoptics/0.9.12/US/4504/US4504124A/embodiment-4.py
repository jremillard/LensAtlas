"""Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d28
    1: (0.89, 14.77, 11.05, 50.866175),
    2: (12.35, 8.45, 6.02, 60.531483),
    3: (21.04, 2.49, 1.83, 70.6033),
}


def rows(d6, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (197.9006, 2.5, 1.80518),  # 1
        (53.9572, 0.5, None),
        (54.566, 6.8, 1.58875),
        (-150.4047, 0.1, None),
        (37.7484, 5.0, 1.58913),  # 5
        (109.16, d6, None),
        (156.3896, 1.2, 1.7725),
        (18.6251, 2.5, None),
        (33.5054, 3.5, 1.76182),
        (-60.0, 1.0, 1.7859),  # 10
        (41.9828, 2.5, None),
        (-30.9917, 1.0, 1.6968),
        (16.811, 3.7, 1.834),
        (97.8635, d14, None),
        (37.4489, 3.5, 1.51454),  # 15
        (-41.1252, 0.11, None),
        (36.1897, 3.0, 1.58913),
        (-73.6336, 1.0, None),
        (-35.572, 1.0, 1.7552),
        (103.4385, d20, None),  # 20
        (55.0435, 4.63, 1.72),
        (-59.1821, 3.29, None),
        (-38.3969, 1.0, 1.834),
        (43.1907, 2.1, None),
        (-155.7016, 2.5, 1.66672),  # 25
        (-30.9272, 0.1, None),
        (110.2227, 2.7, 1.6968),
        (-92.4991, d28, None),  # 28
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
