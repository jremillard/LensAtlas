"""Zoom lens, 11 elements, 7.71 to 74.04 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21, d23
    1: (2.87, 28.42, 4.13, 3.49, 6.128564),
    2: (29.32, 1.97, 7.61, 0.0, 6.13234),
}


def rows(d5, d10, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (76.549, 2.41, 1.84665),  # 1
        (37.797, 8.32, 1.71299),
        (-341.777, 0.19, None),
        (34.746, 4.87, 1.62041),
        (84.466, d5, None),  # 5
        (-296.681, 0.94, 1.834),
        (10.239, 4.14, None),
        (-50.201, 1.28, 1.51823),
        (10.519, 3.28, 1.84665),
        (32.616, d10, None),  # 10
        (0.0, 1.73, None),
        (18.287, 2.24, 1.74399),
        (100.343, d13, None),
        (17.833, 4.44, 1.62041),
        (211.808, 1.38, None),  # 15
        (-21.719, 7.59, 1.84665),
        (16.579, 0.54, None),
        (44.034, 2.68, 1.71299),
        (-21.104, 0.2, None),
        (15.992, 2.64, 1.755),  # 20
        (-1211.31, d21, None),
        (0.0, 5.0, 1.5168),
        (0.0, d23, None),  # 23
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
print(json.dumps(out))
