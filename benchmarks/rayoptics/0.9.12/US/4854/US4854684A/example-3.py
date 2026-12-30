"""Zoom lens, 12 elements, 1 to 2.86 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d25
    1: (0.25, 1.69, 0.34, 0.38, 0.568116),
    2: (1.06, 0.88, 0.68, 0.04, 0.566991),
    3: (1.55, 0.39, 0.34, 0.38, 0.568251),
}


def rows(d5, d10, d11, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (7.375, 0.15, 1.80513),  # 1
        (3.441, 0.71, 1.51633),
        (-10.836, 0.02, None),
        (2.999, 0.45, 1.63854),
        (19.212, d5, None),  # 5
        (-32.391, 0.11, 1.6968),
        (1.295, 0.28, None),
        (-1.718, 0.09, 1.49831),
        (1.718, 0.17, 1.84666),
        (5.535, d10, None),  # 10
        (0.0, d11, None),
        (10.772, 0.19, 1.65844),
        (-3.837, d13, None),
        (1.452, 0.35, 1.65844),
        (-5.79, 0.03, None),  # 15
        (-3.02, 0.11, 1.7552),
        (3.438, 0.69, None),
        (6.897, 0.11, 1.80518),
        (1.644, 0.1, None),
        (3.885, 0.33, 1.60311),  # 20
        (-2.325, 0.02, None),
        (1.544, 0.39, 1.6968),
        (-24.622, 0.22, None),
        (0.0, 0.59, 1.51633),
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
