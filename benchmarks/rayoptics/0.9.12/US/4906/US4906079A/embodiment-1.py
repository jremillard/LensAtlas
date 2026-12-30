"""Zoom lens, 9 elements, 9.279 to 26.242 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.502, 13.597, 0.252522),
    2: (7.569, 1.136, 5.994, 0.252298),
    3: (13.367, 0.5, 0.832, 0.252423),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (21.5528, 1.2, 1.84666),  # 1
        (16.9152, 0.65, None),
        (19.6785, 4.7, 1.6968),
        (-244.2957, d4, None),
        (73.0405, 0.9, 1.6968),  # 5
        (8.7907, 2.5, None),
        (-15.8099, 1.0, 1.6968),
        (27.5815, d8, None),
        (19.761, 1.9, 1.84666),
        (-107.1367, d10, None),  # 10
        (0.0, 1.5, None),
        (11.3607, 5.4561, 1.834),
        (-16.808, 0.2, None),
        (-11.0821, 1.0, 1.84666),
        (10.7766, 4.0108, None),  # 15
        (81.4908, 3.0, 1.6968),
        (-12.475, 0.15, None),
        (48.4255, 2.1, 1.6968),
        (-39.9795, 1.0, None),
        (0.0, 12.0, 1.51633),  # 20
        (0.0, 0.3, None),
        (0.0, 6.0, 1.54771),
        (0.0, 2.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, d25, None),  # 25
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
