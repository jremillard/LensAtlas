"""Zoom lens, 14 elements, 1 to 19.48 mm, f/1.65 to 3.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d29
    1: (0.22, 6.66, 0.55, 2.12, 0.961005),
    2: (5.2, 1.68, 1.94, 0.73, 0.954886),
    3: (6.6, 0.28, 0.01, 2.67, 0.96224),
}


def rows(d6, d12, d18, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (15.492, 0.29, 1.846659),  # 1
        (7.6, 0.22, None),
        (11.946, 0.74, 1.603112),
        (-34.062, 0.05, None),
        (5.459, 0.94, 1.603112),  # 5
        (45.879, d6, None),
        (18.34, 0.15, 1.882997),
        (1.431, 0.5, None),
        (-2.391, 0.15, 1.804),
        (8.122, 0.21, None),  # 10
        (5.326, 0.39, 1.846659),
        (-6.425, d12, None),
        (0.0, 0.32, None),
        (10.085, 0.74, 1.638539),
        (-4.741, 0.05, None),  # 15
        (6.192, 1.14, 1.719995),
        (-2.338, 0.17, 1.846659),
        (-11.14, d18, None),
        (-3.115, 0.52, 1.846659),
        (-1.961, 0.17, 1.603112),  # 20
        (3.973, d21, None),
        (8.417, 0.76, 1.583126),
        (-3.992, 0.05, None),
        (2.907, 0.15, 1.846659),
        (1.605, 0.1, None),  # 25
        (1.678, 0.9, 1.51633),
        (-62.998, 0.49, None),
        (0.0, 1.07, 1.51633),
        (0.0, d29, None),  # 29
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
