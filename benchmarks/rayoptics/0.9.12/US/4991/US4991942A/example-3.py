"""Zoom lens, 13 elements, 12.24 to 39.14 mm, f/2 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.61  # no value depends on it

POSITIONS = {  # d5, d11, d12, d24, d26
    1: (1.38, 17.54, 6.3, 5.0, 4.27),
    2: (9.41, 9.52, 3.96, 7.33, 4.27),
    3: (17.43, 1.49, 1.47, 9.82, 4.27),
}


def rows(d5, d11, d12, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (124.26, 1.5, 1.80518),  # 1
        (49.96, 5.2, 1.51633),
        (-84.17, 0.2, None),
        (28.66, 3.2, 1.60311),
        (64.85, d5, None),  # 5
        (35.98, 1.0, 1.8061),
        (15.08, 3.16, None),
        (-23.81, 1.0, 1.7725),
        (15.58, 1.18, None),
        (18.94, 3.0, 1.84666),  # 10
        (570.7, d11, None),
        (0.0, d12, None),
        (36.67, 1.0, 1.7552),
        (19.37, 0.5, None),
        (24.46, 2.5, 1.7725),  # 15
        (-59.11, 0.15, None),
        (11.81, 3.0, 1.7725),
        (59.51, 2.34, None),
        (-221.31, 3.0, 1.80518),
        (9.45, 2.23, None),  # 20
        (-88.3, 2.0, 1.60311),
        (-18.24, 0.15, None),
        (17.36, 2.5, 1.697),
        (54.87, d24, None),
        (0.0, 7.3, 1.51633),  # 25
        (0.0, d26, None),  # 26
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
