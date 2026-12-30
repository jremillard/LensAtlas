"""Zoom lens, 19 elements, 72 to 193.99 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d14, d22, d24, d27, d32, d34
    1: (3.55932, 36.3561, 1.86104, 2.50539, 11.711, 15.058, 23.87795, 9.73607),
    2: (39.103, 19.9769, 3.7562, 2.4, 9.41711, 17.468, 16.29295, 17.32302),
    3: (61.1932, 1.08809, 7.53637, 8.87949, 1.95377, 18.4803, 8.50055, 25.1059),
}


def rows(d5, d10, d14, d22, d24, d27, d32, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (500.0, 1.99, 1.834),  # 1
        (105.771, 8.57, 1.497),
        (-149.176, 0.1, None),
        (69.0714, 5.76, 1.497),
        (195.431, d5, None),  # 5
        (-95.4875, 1.39, 1.7725),
        (60.8786, 1.6, None),
        (134.479, 1.29, 1.603),
        (40.9439, 2.64, 2.00069),
        (100.515, d10, None),  # 10
        (60.695, 3.41, 1.59319),
        (-452.202, 0.1, None),
        (51.5441, 2.53, 1.6968),
        (171.456, d14, None),
        (0.0, 1.4, None),  # 15
        (-348.825, 1.29, 1.72825),
        (41.809, 2.16, None),
        (74.9298, 1.19, 1.85),
        (38.2117, 3.23, 1.5168),
        (-543.588, 0.28, None),  # 20
        (71.1546, 2.16, 1.90265),
        (311.075, d22, None),
        (70.6244, 1.79, 1.755),
        (2710.11, d24, None),
        (121.18, 1.99, 1.84666),  # 25
        (-85.4601, 0.79, 1.7725),
        (27.6526, d27, None),
        (34.0186, 0.99, 1.90265),
        (25.5061, 8.47, 1.5168),
        (-36.1299, 2.0, None),  # 30
        (-54.7648, 1.7, 1.72916),
        (-1228.74, d32, None),
        (-37.2066, 1.49, 1.804),
        (-150.0, d34, None),
        (0.0, 2.0, 1.5168),  # 35
        (0.0, 0.1, None),  # 36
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
# From surface 34, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[33:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
