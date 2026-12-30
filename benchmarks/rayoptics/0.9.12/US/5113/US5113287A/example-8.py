"""Zoom lens, 8 elements, 39.54 to 84.78 mm, f/3.8 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17
    1: (12.1, 7.571695),
    2: (6.09, 24.363669),
    3: (1.88, 49.562689),
}


def rows(d9, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (16.16, 2.25, 1.58267),  # 1
        (65.3, 1.5, None),
        (-18.38, 2.31, 1.72342),
        (25.47, 0.31, None),
        (41.86, 4.76, 1.51633),  # 5
        (-16.8, 0.16, None),
        (64.91, 1.96, 1.56384),
        (-30.0, 1.2, None),
        (0.0, d9, None),
        (-44.66, 2.83, 1.62004),  # 10
        (-17.18, 2.61, None),
        (-15.01, 1.1, 1.6968),
        (-94.74, 1.22, None),
        (-32.14, 1.5, 1.60311),
        (-37.74, 1.92, None),  # 15
        (-20.26, 1.3, 1.6968),
        (-49.44, d17, None),  # 17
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
