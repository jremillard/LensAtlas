"""Zoom lens, 14 elements, 1 to 7.329 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.123, 3.338, 0.281, 0.637546),
    2: (2.372, 0.681, 0.688, 0.637804),
    3: (3.113, 0.278, 0.351, 0.638405),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (10.825, 0.25, 1.80518),  # 1
        (4.544, 0.94, 1.60311),
        (-16.371, 0.01, None),
        (3.929, 0.5, 1.62299),
        (13.856, d5, None),  # 5
        (28.552, 0.11, 1.834),
        (1.559, 0.43, None),
        (-1.83, 0.1, 1.6968),
        (2.012, 0.31, 1.84666),
        (-17.394, d10, None),  # 10
        (-2.568, 0.1, 1.6968),
        (-29.89, d12, None),
        (0.0, 0.12, None),
        (8.365, 0.45, 1.6968),
        (-2.733, 0.11, None),  # 15
        (4.576, 0.37, 1.60311),
        (-7.34, 0.16, None),
        (-2.513, 0.12, 1.84666),
        (-6.504, 0.01, None),
        (1.808, 0.57, 1.58913),  # 20
        (-38.918, 1.01, None),
        (-3.414, 0.1, 1.834),
        (1.291, 0.13, None),
        (9.168, 0.26, 1.49831),
        (-2.033, 0.01, None),  # 25
        (1.49, 0.49, 1.51633),
        (-4.647, 0.48, None),
        (0.0, 0.57, 1.51633),
        (0.0, d29, None),  # 29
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
