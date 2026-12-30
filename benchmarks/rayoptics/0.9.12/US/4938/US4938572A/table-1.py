"""Zoom lens for a microfilm projector, 114 to 79.6 mm, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15, d17
    1: (2.0, 2.5, 94.198, 0.107639),
    2: (22.88, 28.213, 47.563, 0.104474),
    3: (32.682, 60.08, 5.9, 0.099058),
}


def rows(d4, d11, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (41.182, 2.2, 1.8061),  # 1
        (29.035, 6.283, None),
        (28.868, 3.5, 1.80518),
        (33.782, d4, None),
        (29.991, 5.5, 1.67),  # 5
        (253.349, 3.223, None),
        (-75.305, 8.0, 1.64769),
        (28.222, 2.814, None),
        (0.0, 2.0, None),
        (62.888, 3.0, 1.67),  # 10
        (-49.135, d11, None),
        (-47.3, 4.238, 1.7433),
        (-33.749, 4.669, None),
        (-32.298, 2.868, 1.48749),
        (-123.192, d15, None),  # 15
        (0.0, 3.0, 1.5168),
        (0.0, d17, None),  # 17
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
