"""Zoom lens, 9 elements, 2.24 to 4.48 mm, f/1.45 to 1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

POSITIONS = {  # d8, d9, d19, d21
    1: (8.18, 5.42, 3.45, -0.002199),
    2: (3.59, 3.55, 5.33, -0.006642),
    3: (2.23, 1.67, 7.21, -0.005946),
}


def rows(d8, d9, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (15.08, 1.0, 1.7725),  # 1
        (5.8, 4.35, None),
        (-147.74, 2.0, 1.7725),
        (12.98, 0.83, None),
        (16.72, 2.0, 1.71299),  # 5
        (7.28, 0.97, None),
        (7.53, 2.76, 1.84665),
        (11.53, d8, None),
        (0.0, d9, None),
        (15.14, 1.94, 1.804),  # 10
        (-30.23, 0.15, None),
        (7.59, 2.46, 1.62041),
        (29.83, 0.61, None),
        (-20.56, 2.5, 1.84665),
        (7.06, 0.41, None),  # 15
        (20.15, 1.71, 1.62041),
        (-13.54, 0.16, None),
        (10.05, 1.81, 1.69679),
        (-37.76, d19, None),
        (0.0, 3.32, 1.5168),  # 20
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
