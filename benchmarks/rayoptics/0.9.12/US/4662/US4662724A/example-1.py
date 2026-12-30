"""Zoom lens, 15 elements, 60.4 to 209.7 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d26
    1: (1.2, 25.03, 3.01, 35.330125),
    2: (25.11, 14.44, 1.64, 47.285455),
    3: (43.21, 0.75, 6.28, 56.330956),
}


def rows(d5, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (158.169, 1.47, 1.7495),  # 1
        (59.886, 7.33, 1.48749),
        (-531.005, 0.17, None),
        (72.905, 6.9, 1.48749),
        (-311.442, d5, None),  # 5
        (-199.936, 1.99, 1.75692),
        (-80.887, 0.78, 1.80218),
        (38.41, 4.92, None),
        (-29.996, 0.78, 1.58913),
        (60.669, 3.45, 1.90837),  # 10
        (-194.902, d11, None),
        (133.654, 3.28, 1.53172),
        (-90.72, 0.17, None),
        (75.016, 5.87, 1.4645),
        (-39.498, 1.29, 1.79504),  # 15
        (-141.145, d16, None),
        (47.598, 4.31, 1.6172),
        (-211.249, 3.37, None),
        (-322.764, 2.76, 1.4645),
        (-61.686, 1.21, None),  # 20
        (-61.922, 1.38, 1.80518),
        (-212.617, 39.86, None),
        (-19.636, 1.99, 1.713),
        (-35.614, 0.09, None),
        (134.054, 2.42, 1.64831),  # 25
        (-178.821, d26, None),  # 26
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
