"""Zoom lens, 10 elements, 0.95 to 1.35 mm, f/5.26 to 5.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.047  # no value depends on it

POSITIONS = {  # d8, d11, d15, d24
    1: (0.5, 0.35, 1.63, -0.079534),
    2: (0.5, 1.04, 0.93, -0.314601),
    3: (0.5, 1.81, 0.16, -0.733402),
    4: (0.35, 1.96, 0.16, -0.821837),
}


def rows(d8, d11, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.36, 1.883),  # 1
        (0.996, 0.82, None),
        (0.0, 0.31, 1.514),
        (0.0, 0.37, None),
        (-6.212, 0.6, 1.51742),  # 5
        (7.399, 0.24, None),
        (20.66, 1.09, 1.51633),
        (-1.988, d8, None),
        (5.439, 0.9, 1.7725),
        (-3.566, 0.31, 1.92286),  # 10
        (-8.344, d11, None),
        (12.0, 0.03, None),
        (0.0, 0.28, 1.48749),
        (1.2, 0.32, 1.5927),
        (1.542, d15, None),  # 15
        (2.648, 1.45, 1.48749),
        (-11.997, 0.16, None),
        (2.523, 1.47, 1.48749),
        (-1.897, 0.4, 1.92286),
        (-4.42, 0.15, None),  # 20
        (0.0, 0.4, 1.523),
        (0.0, 0.5, None),
        (0.0, 1.6, 1.51633),
        (0.0, d24, None),  # 24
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
