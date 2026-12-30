"""Zoom lens, 20 elements, 72 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d22, d27, d38
    1: (2.362, 56.484, 0.571, 10.219, 1.5, 54.022878),
    2: (38.535, 20.311, 0.751, 8.427, 3.112, 54.022434),
    3: (57.846, 1.0, 0.4, 10.39, 1.5, 54.022758),
}


def rows(d5, d13, d18, d22, d27, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (209.217, 2.0, 1.71736),  # 1
        (104.417, 7.637, 1.49782),
        (-2092.173, 0.1, None),
        (112.007, 6.134, 1.59319),
        (1164.045, d5, None),  # 5
        (63.157, 1.8, 1.85026),
        (34.56, 8.096, None),
        (-115.209, 1.8, 1.59319),
        (110.406, 0.1, None),
        (52.334, 5.333, 1.84666),  # 10
        (-8886.035, 2.187, None),
        (-88.86, 1.8, 1.788),
        (207.358, d13, None),
        (95.395, 3.759, 2.00069),
        (-2800.83, 0.1, None),  # 15
        (47.756, 3.817, 1.734),
        (95.816, 8.59, None),
        (0.0, d18, None),
        (180.046, 1.8, 1.902),
        (33.85, 1.911, None),  # 20
        (58.38, 3.548, 1.816),
        (394.711, d22, None),
        (93.269, 6.62, 1.70154),
        (-33.861, 1.8, 2.001),
        (-218.531, 0.1, None),  # 25
        (46.267, 5.899, 1.49782),
        (-64.616, d27, None),
        (-485.482, 1.8, 1.84666),
        (42.126, 4.733, None),
        (-162.582, 1.2, 1.79504),  # 30
        (133.214, 2.639, None),
        (-291.694, 4.59, 1.84666),
        (-26.915, 1.2, 1.68893),
        (95.843, 7.845, None),
        (84.273, 6.483, 2.001),  # 35
        (-52.568, 6.934, None),
        (-38.8, 1.8, 2.001),
        (-91.801, d38, None),  # 38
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
