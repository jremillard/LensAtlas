"""Zoom lens, 15 elements, 60.4 to 209.7 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d26
    1: (1.19, 25.19, 2.7, 35.499467),
    2: (25.03, 14.57, 1.4, 47.411292),
    3: (43.09, 0.83, 6.12, 56.408716),
}


def rows(d5, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (158.169, 1.47, 1.7495),  # 1
        (59.886, 7.33, 1.48749),
        (-531.004, 0.17, None),
        (73.017, 6.9, 1.48749),
        (-309.35, d5, None),  # 5
        (-207.292, 1.99, 1.69895),
        (-77.138, 0.78, 1.78797),
        (37.73, 5.18, None),
        (-29.051, 0.78, 1.5168),
        (59.175, 3.54, 1.90837),  # 10
        (-480.76, d11, None),
        (115.19, 3.28, 1.53172),
        (-90.119, 0.17, None),
        (80.274, 5.87, 1.4645),
        (-38.665, 1.29, 1.79504),  # 15
        (-143.882, d16, None),
        (46.938, 4.49, 1.56883),
        (-157.775, 3.37, None),
        (-260.723, 2.5, 1.4645),
        (-65.925, 1.21, None),  # 20
        (-62.876, 1.38, 1.80518),
        (-169.462, 39.864, None),
        (-19.804, 1.99, 1.713),
        (-35.74, 0.09, None),
        (134.054, 2.42, 1.64831),  # 25
        (-196.037, d26, None),  # 26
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
