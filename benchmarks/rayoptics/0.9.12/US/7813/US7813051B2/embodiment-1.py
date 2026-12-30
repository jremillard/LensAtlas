"""Zoom lens, 20 elements, 25.75 to 340.01 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d22, d29, d35
    1: (1.5, 39.68, 9.35, 5.92, 37.007196),
    2: (43.53, 16.92, 5.44, 7.51, 67.066235),
    3: (76.18, 3.0, 1.86, 1.3, 79.328021),
}


def rows(d6, d14, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (147.289, 2.8, 1.834),  # 1
        (73.373, 0.1, None),
        (73.067, 9.9, 1.497),
        (-401.55, 0.1, None),
        (67.171, 7.8, 1.497),  # 5
        (316.145, d6, None),
        (46.523, 1.3, 1.834),
        (21.484, 4.2, None),
        (250.065, 1.2, 1.7725),
        (40.012, 2.9, 1.74077),  # 10
        (89.138, 5.0, None),
        (-29.753, 1.3, 1.7725),
        (24.12, 3.5, 1.80518),
        (-183.567, d14, None),
        (28.031, 3.6, 1.5924),  # 15
        (-69.503, 0.1, None),
        (51.004, 3.5, 1.497),
        (-35.596, 1.2, 1.834),
        (-1912.263, 2.0, None),
        (-36.262, 1.2, 1.744),  # 20
        (20.644, 3.1, 1.801),
        (95.966, d22, None),
        (-3510.212, 6.3, 1.53172),
        (-29.0, 1.2, None),
        (64.665, 3.0, 1.618),  # 25
        (-151.192, 0.1, None),
        (28.441, 5.3, 1.48749),
        (-27.016, 1.2, 1.801),
        (120.479, d29, None),
        (-96.004, 1.2, 1.804),  # 30
        (38.687, 1.3, None),
        (1678.734, 1.2, 1.8061),
        (30.259, 0.1, None),
        (28.292, 4.1, 1.6727),
        (-49.617, d35, None),  # 35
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
