"""Zoom lens, 15 elements, 152.91 to 294 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d29
    1: (4.55, 40.74, 90.714439),
    2: (12.77, 25.61, 97.636532),
    3: (20.76, 2.02, 113.240174),
}


def rows(d8, d15, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (132.567, 2.6, 1.72825),  # 1
        (101.001, 0.2, None),
        (102.442, 7.78, 1.497),
        (-455.02, 13.75, None),
        (93.21, 2.4, 1.62588),  # 5
        (59.489, 0.27, None),
        (59.954, 8.11, 1.497),
        (1219.994, d8, None),
        (662.798, 1.8, 1.6935),
        (68.719, 3.73, None),  # 10
        (-113.449, 1.8, 1.6779),
        (60.403, 4.86, 1.80518),
        (-318.105, 1.25, None),
        (-100.33, 1.8, 1.7725),
        (580.386, d15, None),  # 15
        (0.0, 2.0, None),
        (742.799, 2.88, 1.6968),
        (-197.523, 0.1, None),
        (166.711, 5.42, 1.51633),
        (-74.997, 1.8, 1.80518),  # 20
        (-192.798, 0.62, None),
        (39.454, 5.2, 1.48749),
        (106.117, 6.19, None),
        (-537.502, 1.8, 1.80518),
        (239.534, 27.25, None),  # 25
        (136.649, 4.2, 1.60342),
        (-103.545, 17.76, None),
        (-32.608, 2.2, 1.6968),
        (-88.75, d29, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
