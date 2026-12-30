"""Zoom projection lens, 14 elements, 100 to 154.34 mm, f/2.5 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d18, d24, d28
    1: (61.13, 29.66, 21.88, 3.38, 22.629825),
    2: (36.56, 33.09, 18.45, 19.22, 22.630145),
    3: (3.14, 44.81, 6.73, 31.16, 22.632163),
}


def rows(d8, d13, d18, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (-1988.193, 9.69, 1.7725),  # 1
        (-296.881, 0.29, None),
        (186.766, 4.84, 1.48749),
        (71.563, 29.18, None),
        (-86.237, 4.54, 1.48749),  # 5
        (431.8, 3.03, None),
        (370.629, 7.57, 1.84666),
        (-1187.571, d8, None),
        (129.582, 9.69, 1.60311),
        (-263.492, 0.45, None),  # 10
        (152.292, 13.02, 1.6968),
        (-90.645, 3.63, 1.7552),
        (-887.546, d13, None),
        (-134.654, 3.63, 1.63854),
        (87.77, 2.97, None),  # 15
        (166.658, 6.66, 1.6968),
        (-963.346, 3.63, 1.80518),
        (273.134, d18, None),
        (-240.499, 13.63, 1.6968),
        (-96.487, 6.96, None),  # 20
        (-62.03, 7.57, 1.74077),
        (-85.5, 1.57, None),
        (-236.107, 12.11, 1.6968),
        (-106.664, d24, None),
        (174.522, 16.65, 1.6968),  # 25
        (-946.85, 4.54, None),
        (0.0, 90.84, 1.51633),
        (0.0, d28, None),  # 28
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
