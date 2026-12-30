"""Zoom lens, 11 elements, 100 to 198 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d22
    1: (144.45, 136.83741),
    2: (61.64, 168.689656),
    3: (4.11, 212.412801),
}


def rows(d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (473.75, 22.06, 1.6668),  # 1
        (-3737.097, 0.4, None),
        (4028.226, 9.92, 1.72342),
        (109.355, 47.54, None),
        (-1378.871, 17.3, 1.60323),  # 5
        (-234.516, 1.21, None),
        (-410.992, 7.78, 1.7725),
        (134.052, 15.18, None),
        (144.407, 22.67, 1.6727),
        (3193.096, d10, None),  # 10
        (213.786, 8.19, 1.51633),
        (1546.169, 0.43, None),
        (113.71, 27.18, 1.51633),
        (1069.274, 0.4, None),
        (89.435, 15.08, 1.51633),  # 15
        (766.573, 13.39, None),
        (-368.048, 18.23, 1.71736),
        (67.323, 13.31, None),
        (-688.911, 8.63, 1.62041),
        (-135.04, 0.4, None),  # 20
        (175.766, 8.63, 1.62374),
        (618.77, d22, None),  # 22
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
