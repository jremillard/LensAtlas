"""Zoom lens, 10 elements, 10.3 to 29.1 mm, f/2.5 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.51  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (2.41, 11.39, 3.41, 1.8, 5.586047),
    2: (8.46, 5.34, 2.03, 3.18, 5.586134),
    3: (12.29, 1.52, 4.81, 0.4, 5.584338),
}


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (111.661, 1.2, 1.80518),  # 1
        (24.066, 3.8, 1.60311),
        (-91.735, 0.15, None),
        (18.137, 2.8, 1.83481),
        (50.183, d5, None),  # 5
        (-2132.657, 0.8, 1.7725),
        (6.976, 2.29, None),
        (-502.571, 0.8, 1.816),
        (13.652, 0.15, None),
        (10.393, 1.8, 1.84666),  # 10
        (35.684, d11, None),
        (0.0, d12, None),
        (50.451, 2.0, 1.834),
        (-20.393, 0.15, None),
        (7.388, 2.5, 1.62299),  # 15
        (-9776.203, 0.31, None),
        (-50.802, 2.8, 1.84666),
        (6.361, 2.13, None),
        (21.139, 2.0, 1.71299),
        (-22.616, d20, None),  # 20
        (0.0, 6.0, 1.51633),
        (0.0, d22, None),  # 22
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
