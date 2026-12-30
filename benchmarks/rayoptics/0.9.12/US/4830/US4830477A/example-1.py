"""Zoom lens, 17 elements, 71.5 to 246 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d24, d27, d31
    1: (0.496, 45.511, 7.0, 26.311, 4.0, 32.554638),
    2: (26.42, 22.906, 3.682, 26.311, 4.0, 32.570382),
    3: (34.999, 1.456, 16.552, 26.311, 4.0, 32.590293),
    4: (34.999, 1.456, 2.275, 18.811, 25.778, 32.588176),
}


def rows(d6, d11, d14, d24, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (110.51, 2.7, 1.76182),  # 1
        (70.06, 0.1, None),
        (71.1, 7.0, 1.43387),
        (-1092.86, 0.1, None),
        (64.71, 6.0, 1.48749),  # 5
        (-1456.43, d6, None),
        (712.07, 2.19, 1.816),
        (50.43, 4.3, None),
        (-45.41, 2.09, 1.7865),
        (47.68, 4.23, 1.84666),  # 10
        (-265.7, d11, None),
        (97.53, 6.0, 1.51742),
        (-35.61, 1.5, 1.69895),
        (-80.27, d14, None),
        (0.0, 1.0, None),  # 15
        (119.52, 3.5, 1.5927),
        (-14115.43, 0.15, None),
        (68.95, 3.5, 1.56444),
        (120.41, 0.15, None),
        (37.32, 10.04, 1.51118),  # 20
        (-250.17, 9.78, 1.84666),
        (32.53, 5.07, None),
        (109.28, 3.0, 1.69895),
        (-71.94, d24, None),
        (-50.85, 3.5, 1.834),  # 25
        (-22.16, 1.0, 1.7725),
        (1071.61, d27, None),
        (-24.94, 1.83, 1.816),
        (-55.23, 0.15, None),
        (342.35, 5.0, 1.51118),  # 30
        (-33.51, d31, None),  # 31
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
