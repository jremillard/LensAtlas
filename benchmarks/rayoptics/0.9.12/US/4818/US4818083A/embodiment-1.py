"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d24, d28
    1: (1.0, 30.658, 14.494, 3.0, 0.8207316),
    2: (18.453, 13.206, 9.838, 7.656, 0.8205116),
    3: (30.158, 1.5, 12.332, 5.162, 0.821051),
}


def rows(d6, d11, d18, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (160.1139, 1.5, 1.80518),  # 1
        (56.7068, 0.6, None),
        (63.5411, 8.7, 1.60311),
        (-118.9448, 0.15, None),
        (34.664, 5.9, 1.60311),  # 5
        (96.5476, d6, None),
        (56.5891, 1.0, 1.834),
        (14.128, 5.8, None),
        (-16.8744, 1.0, 1.697),
        (21.7195, 3.8, 1.84666),  # 10
        (-80.2671, d11, None),
        (45.6568, 4.9, 1.7725),
        (-60.9922, 1.0, None),
        (0.0, 3.0, None),
        (27.0781, 3.6, 1.6968),  # 15
        (158.3382, 1.8, None),
        (-55.6584, 1.1, 1.84666),
        (67.479, d18, None),
        (441.5308, 1.2, 1.84666),
        (29.7156, 1.0, None),  # 20
        (62.2357, 3.8, 1.6968),
        (-31.9184, 0.15, None),
        (21.5326, 3.3, 1.6968),
        (118.4843, d24, None),
        (0.0, 14.0, 1.51633),  # 25
        (0.0, 1.0, None),
        (0.0, 6.0, 1.51633),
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
