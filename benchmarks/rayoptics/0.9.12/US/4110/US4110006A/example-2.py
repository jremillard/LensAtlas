"""Zoom lens, 19 elements, 150 to 600 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d19, d24, d34
    1: (1.025, 41.72, 114.796, 122.2175),
    2: (99.236, 29.416, 28.889, 122.2234),
    3: (149.045, 4.938, 3.558, 122.2298),
}


def rows(d14, d19, d24, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (342.83, 8.21, 1.48749),  # 1
        (-659.02, 0.2, None),
        (142.563, 8.19, 1.497),
        (379.93, 30.86, None),
        (1244.89, 3.5, 1.7859),  # 5
        (221.79, 6.31, None),
        (506.57, 3.5, 1.7859),
        (184.013, 38.52, None),
        (328.07, 6.86, 1.497),
        (-475.08, 0.2, None),  # 10
        (160.086, 6.15, 1.497),
        (541.485, 2.0, None),
        (514.7, 3.0, 1.5163),
        (281.96, d14, None),
        (-827.66, 1.5, 1.6425),  # 15
        (60.371, 8.09, None),
        (-65.481, 1.5, 1.6425),
        (64.303, 4.28, 1.8051),
        (1404.9, d19, None),
        (527.33, 4.61, 1.6031),  # 20
        (-77.35, 0.2, None),
        (126.845, 5.33, 1.48749),
        (-81.459, 1.5, 1.834),
        (-5600.0, d24, None),
        (160.766, 4.0, 1.48749),  # 25
        (-326.67, 1.0, None),
        (49.852, 6.51, 1.497),
        (-250.05, 2.0, 1.59551),
        (75.885, 43.03, None),
        (-225.6, 1.5, 1.53375),  # 30
        (93.124, 1.84, None),
        (176.451, 1.5, 1.79952),
        (36.268, 4.78, 1.62004),
        (-117.14, d34, None),  # 34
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
