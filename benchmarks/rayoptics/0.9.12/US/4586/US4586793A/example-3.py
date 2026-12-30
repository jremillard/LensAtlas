"""Zoom lens, 13 elements, 100 to 280 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d26
    1: (140.8, 130.75),
    2: (46.42, 192.46),
    3: (0.92, 275.78),
}


def rows(d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (476.533, 18.37, 1.60311),  # 1
        (-31427.113, 0.46, None),
        (265.367, 6.74, 1.804),
        (74.316, 30.68, None),
        (1359.336, 14.41, 1.63636),  # 5
        (-204.127, 1.18, None),
        (-196.061, 4.43, 1.804),
        (292.534, 4.4, None),
        (120.943, 11.49, 1.80518),
        (239.607, d10, None),  # 10
        (154.329, 10.34, 1.713),
        (-2409.517, 0.24, None),
        (88.781, 10.51, 1.7725),
        (174.94, 9.73, None),
        (0.0, 0.0, None),  # 15
        (89.161, 9.3, 1.713),
        (172.033, 2.99, None),
        (1281.339, 7.48, 1.84666),
        (59.078, 10.56, None),
        (231.158, 14.38, 1.762),  # 20
        (-165.225, 0.57, None),
        (-1151.822, 5.37, 1.56732),
        (-359.383, 4.04, 1.79952),
        (185.2, 10.35, None),
        (269.834, 7.01, 1.6668),  # 25
        (-564.432, d26, None),  # 26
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
