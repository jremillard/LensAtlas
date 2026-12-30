"""Zoom lens, 14 elements, 1 to 7.329 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.118, 3.328, 0.296, 0.647163),
    2: (2.367, 0.672, 0.704, 0.646057),
    3: (3.107, 0.269, 0.366, 0.650518),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (10.798, 0.25, 1.80518),  # 1
        (4.553, 0.94, 1.60311),
        (-17.37, 0.01, None),
        (3.807, 0.5, 1.62299),
        (12.848, d5, None),  # 5
        (11.253, 0.11, 1.834),
        (1.435, 0.43, None),
        (-1.704, 0.1, 1.6968),
        (2.133, 0.31, 1.84666),
        (-11.236, d10, None),  # 10
        (-2.656, 0.1, 1.6968),
        (-47.928, d12, None),
        (0.0, 0.12, None),
        (7.725, 0.43, 1.6968),
        (-2.808, 0.11, None),  # 15
        (4.605, 0.38, 1.60311),
        (-7.355, 0.24, None),
        (-2.415, 0.11, 1.84666),
        (-6.245, 0.01, None),
        (1.875, 0.53, 1.58913),  # 20
        (-28.09, 1.07, None),
        (-4.566, 0.1, 1.834),
        (1.221, 0.14, None),
        (5.864, 0.26, 1.49831),
        (-2.392, 0.01, None),  # 25
        (1.407, 0.43, 1.51633),
        (-4.975, 0.48, None),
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
