"""Zoom lens, 14 elements, 5.97 to 56.3 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d13, d31
    1: (0.86, 23.25, 4.96, 4.901546),
    2: (24.08, 4.2, 0.79, 4.894436),
}


def rows(d5, d11, d13, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (73.562, 1.5, 1.80518),  # 1
        (30.517, 8.02, 1.62041),
        (-451.012, 0.1, None),
        (30.134, 4.58, 1.7725),
        (98.137, d5, None),  # 5
        (52.445, 1.2, 1.804),
        (7.519, 3.85, None),
        (-16.739, 1.2, 1.7725),
        (37.727, 0.1, None),
        (18.98, 2.08, 1.84666),  # 10
        (-80.922, d11, None),
        (-23.3, 1.2, 1.6968),
        (-382.905, d13, None),
        (0.0, 0.5, 1.51633),
        (0.0, 3.8, None),  # 15
        (78.0, 4.36, 1.7725),
        (-23.725, 0.1, None),
        (20.382, 4.39, 1.51633),
        (-65.0, 2.49, None),
        (-20.65, 1.2, 1.84666),  # 20
        (0.0, 0.1, None),
        (11.652, 4.64, 1.51633),
        (102.957, 3.93, None),
        (29.21, 1.2, 1.834),
        (7.6, 1.33, None),  # 25
        (15.243, 2.31, 1.51633),
        (-44.7, 0.1, None),
        (24.854, 2.05, 1.51633),
        (-29.92, 1.0, None),
        (0.0, 4.7, 1.49782),  # 30
        (0.0, d31, None),  # 31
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
print(json.dumps(out))
