"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.03 to 1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (31.861, 1.5, 0.02660631),
    2: (15.773, 8.641, 0.02666502),
    3: (1.9, 26.325, 0.02679708),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (498.738, 1.2, 1.691),  # 1
        (46.086, 1.9, None),
        (-86.045, 1.2, 1.691),
        (23.843, 3.4, 1.7552),
        (79.93, d5, None),  # 5
        (144.02, 2.8, 1.713),
        (-54.318, 0.1, None),
        (36.851, 4.9, 1.713),
        (-24.082, 1.1, 1.80518),
        (-102.904, d10, None),  # 10
        (0.0, 1.5, None),
        (11.333, 5.0, 1.7725),
        (12.134, 2.5, None),
        (-37.157, 1.5, 1.7569),
        (9.871, 2.6, None),  # 15
        (-258.654, 2.0, 1.713),
        (-16.929, 0.1, None),
        (16.67, 2.9, 1.713),
        (-22.962, 2.0, None),
        (0.0, 8.5, 1.45851),  # 20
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
