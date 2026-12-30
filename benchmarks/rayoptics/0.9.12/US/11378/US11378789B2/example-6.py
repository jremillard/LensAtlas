"""Zoom lens, 20 elements, 72 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d27, d34, d38
    1: (1.521, 62.155, 3.012, 16.469, 54.023194),
    2: (41.085, 22.591, 5.214, 14.267, 54.022613),
    3: (62.676, 1.0, 3.012, 16.469, 54.023705),
}


def rows(d5, d13, d27, d34, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (305.688, 2.0, 2.001),  # 1
        (150.562, 7.637, 1.49782),
        (-305.688, 0.388, None),
        (98.919, 5.711, 1.59319),
        (337.701, d5, None),  # 5
        (63.626, 1.8, 1.83481),
        (35.642, 8.122, None),
        (-178.975, 1.8, 1.83481),
        (122.68, 0.1, None),
        (56.817, 5.606, 1.84666),  # 10
        (-368.672, 2.05, None),
        (-83.616, 1.8, 1.83481),
        (439.879, d13, None),
        (54.063, 5.535, 1.83481),
        (1523.725, 3.217, None),  # 15
        (35.572, 5.147, 1.49782),
        (94.772, 2.445, None),
        (0.0, 4.024, None),
        (542.012, 1.8, 1.84666),
        (30.977, 6.028, None),  # 20
        (-163.351, 1.5, 1.84666),
        (551.731, 2.964, 1.83481),
        (-101.378, 0.1, None),
        (78.695, 2.796, 1.83481),
        (384.076, 1.5, None),  # 25
        (42.639, 3.374, 1.83481),
        (125.042, d27, None),
        (-112.803, 1.8, 1.84666),
        (-133.884, 1.5, None),
        (-123.796, 1.2, 1.85026),  # 30
        (39.851, 3.871, None),
        (67.564, 5.41, 1.84666),
        (-29.747, 1.2, 1.62588),
        (47.523, d34, None),
        (101.685, 7.81, 1.618),  # 35
        (-33.877, 0.1, None),
        (-36.492, 1.8, 1.85026),
        (-90.596, d38, None),  # 38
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
