"""Zoom lens, 15 elements, 36 to 130.76 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d27, d29
    1: (3.03, 29.34, 2.0, 48.071515),
    2: (16.49, 16.07, 15.27, 48.07235),
    3: (31.3, 0.28, 31.06, 48.072486),
}


def rows(d6, d13, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (98.314, 1.8, 1.80518),  # 1
        (52.192, 0.02, None),
        (53.844, 6.54, 1.6968),
        (458.722, 0.12, None),
        (89.367, 4.44, 1.6968),  # 5
        (2920.068, d6, None),
        (-520.762, 1.06, 1.883),
        (22.581, 7.26, None),
        (-81.293, 0.9, 1.834),
        (23.882, 3.2, 1.84666),  # 10
        (-1167.579, 0.12, None),
        (33.756, 3.2, 1.80518),
        (52.467, d13, None),
        (0.0, 1.0, None),
        (49.976, 3.2, 1.883),  # 15
        (-292.389, 0.12, None),
        (25.873, 6.2, 1.6393),
        (-54.613, 3.5, 1.84666),
        (47.829, 0.59, None),
        (60.382, 2.85, 1.49831),  # 20
        (104.765, 1.05, None),
        (-173.517, 3.38, 1.8061),
        (25.605, 4.04, None),
        (90.462, 3.09, 1.48749),
        (-31.882, 0.12, None),  # 25
        (100.106, 4.21, 1.618),
        (-729.101, d27, None),
        (-215.445, 2.8, 1.618),
        (-108.605, d29, None),  # 29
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
