"""Zoom lens, 6 elements, 10 to 15.967 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.5  # no value depends on it

POSITIONS = {  # d1, d3, d5, d7, d16
    1: (5.843, 0.405, 0.485, 1.353, 3.22897),
    2: (5.741, 0.507, 0.949, 0.889, 3.22845),
    3: (5.843, 0.405, 1.514, 0.324, 3.22905),
}


def rows(d1, d3, d5, d7, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (3.6592, 1.2439, 1.51633),
        (10.2654, d3, None),
        (0.0, 3.0216, 1.54869),
        (0.0, d5, None),  # 5
        (-3.4923, 0.3241, 1.883),
        (6.8817, d7, None),
        (0.0, 1.2156, 1.6968),
        (-4.6677, 0.081, None),
        (13.6167, 1.2966, 1.51633),  # 10
        (-12.0608, 0.081, None),
        (4.0944, 1.8233, 1.6968),
        (0.0, 0.5673, 1.6727),
        (3.2164, 0.8509, None),
        (0.0, 1.6207, 1.54869),  # 15
        (0.0, d16, None),  # 16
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
