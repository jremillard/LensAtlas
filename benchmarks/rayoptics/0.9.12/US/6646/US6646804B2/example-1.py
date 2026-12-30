"""Zoom lens, 21 elements, 72.5 to 194.99 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d17, d23, d41
    1: (7.03, 1.8, 33.14, 12.09, 60.519267),
    2: (13.28, 9.85, 25.43, 5.5, 60.523196),
    3: (34.81, 17.55, 0.7, 1.0, 60.532373),
}


def rows(d6, d10, d17, d23, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (419.962, 2.8, 1.7495),  # 1
        (132.534, 0.23, None),
        (138.957, 7.52, 1.497),
        (-407.574, 0.1, None),
        (90.528, 6.64, 1.497),  # 5
        (332.596, d6, None),
        (47.719, 2.5, 1.84666),
        (41.657, 1.82, None),
        (49.949, 8.77, 1.48749),
        (6214.652, d10, None),  # 10
        (1840.842, 1.4, 1.8061),
        (36.505, 5.55, None),
        (-86.16, 1.4, 1.48749),
        (38.587, 5.08, 1.84666),
        (422.938, 2.47, None),  # 15
        (-67.77, 1.4, 1.71299),
        (304.729, d17, None),
        (218.633, 7.01, 1.497),
        (-34.066, 1.1, None),
        (-32.873, 1.45, 1.6668),  # 20
        (-82.289, 0.15, None),
        (138.166, 3.0, 1.84666),
        (0.0, d23, None),
        (0.0, 0.25, None),
        (53.68, 5.0, 1.7725),  # 25
        (138.666, 7.32, None),
        (44.371, 3.0, 1.84666),
        (23.175, 0.15, None),
        (23.436, 7.0, 1.60311),
        (-203.339, 2.99, None),  # 30
        (269.475, 3.5, 1.84666),
        (-82.499, 1.35, 1.6935),
        (31.261, 3.9, None),
        (-66.833, 1.35, 1.6935),
        (136.353, 4.79, None),  # 35
        (113.45, 8.89, 1.497),
        (-22.151, 0.5, None),
        (-22.027, 1.8, 1.834),
        (-49.895, 4.22, None),
        (117.787, 4.0, 1.834),  # 40
        (-182.364, d41, None),  # 41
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
