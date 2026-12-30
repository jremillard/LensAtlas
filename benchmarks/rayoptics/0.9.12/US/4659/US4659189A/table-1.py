"""Zoom lens, 15 elements, 100 to 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (4.8981, 38.3929, 26.6852, 73.171755),
    2: (46.2258, 19.2287, 4.5217, 73.173139),
    3: (59.9983, 0.0678, 9.9101, 73.175781),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (132.417, 2.95, 1.7495),  # 1
        (67.277, 7.86, 1.48749),
        (1859.198, 0.2, None),
        (86.296, 6.88, 1.43387),
        (-475.658, d5, None),  # 5
        (-178.429, 1.47, 1.6968),
        (59.454, 2.78, None),
        (-78.609, 1.47, 1.6968),
        (41.786, 3.54, 1.84666),
        (233.772, d10, None),  # 10
        (126.853, 5.6, 1.53375),
        (-34.309, 2.36, 1.80518),
        (-61.011, d13, None),
        (22.517, 6.39, 1.54739),
        (-309.651, 1.47, 1.7725),  # 15
        (74.975, 1.08, None),
        (32.59, 2.46, 1.834),
        (14.974, 6.39, 1.60311),
        (47.289, 13.57, None),
        (188.208, 2.46, 1.56732),  # 20
        (-50.767, 1.31, None),
        (-19.742, 1.47, 1.7725),
        (28.735, 4.42, 1.5927),
        (-52.809, d24, None),  # 24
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
