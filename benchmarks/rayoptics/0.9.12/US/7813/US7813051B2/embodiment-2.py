"""Zoom lens, 20 elements, 25.75 to 340 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d22, d29, d35
    1: (1.5, 27.6, 10.39, 1.9, 38.51417),
    2: (55.17, 13.85, 5.18, 3.03, 74.205945),
    3: (88.91, 3.0, 1.86, 8.07, 63.340287),
}


def rows(d6, d14, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (146.247, 2.8, 1.834),  # 1
        (73.784, 0.1, None),
        (72.161, 10.0, 1.497),
        (-493.592, 0.2, None),
        (75.013, 8.3, 1.497),  # 5
        (335.667, d6, None),
        (40.893, 1.3, 1.804),
        (21.031, 2.9, None),
        (161.854, 1.2, 1.816),
        (14.699, 4.2, 1.71736),  # 10
        (70.17, 1.8, None),
        (-27.984, 1.2, 1.7725),
        (21.33, 3.4, 1.80518),
        (160.769, d14, None),
        (28.754, 3.6, 1.603),  # 15
        (-56.586, 0.1, None),
        (39.606, 3.6, 1.497),
        (-37.85, 1.2, 1.8061),
        (-316.542, 2.0, None),
        (-35.723, 1.2, 1.755),  # 20
        (24.679, 2.9, 1.74),
        (123.454, d22, None),
        (-1655.26, 5.2, 1.51633),
        (-29.836, 0.1, None),
        (59.743, 2.9, 1.618),  # 25
        (-138.66, 0.1, None),
        (26.626, 5.6, 1.48749),
        (-28.045, 1.2, 1.80518),
        (155.895, d29, None),
        (-75.649, 1.2, 1.816),  # 30
        (40.903, 10.03, None),
        (388.307, 1.2, 1.804),
        (29.107, 0.2, None),
        (29.003, 6.0, 1.6727),
        (-44.458, d35, None),  # 35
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
