"""Zoom lens, 11 elements, 7.77 to 74.63 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21, d23
    1: (3.04, 27.77, 4.88, 2.73, 6.835869),
    2: (29.03, 1.78, 7.61, 0.0, 6.82291),
}


def rows(d5, d10, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (66.832, 3.0, 1.84665),  # 1
        (35.296, 8.7, 1.71299),
        (-405.213, 0.18, None),
        (35.301, 4.58, 1.62041),
        (76.398, d5, None),  # 5
        (-245.608, 1.06, 1.834),
        (10.163, 4.28, None),
        (-49.861, 1.78, 1.51823),
        (10.388, 3.21, 1.84665),
        (29.847, d10, None),  # 10
        (0.0, 0.98, None),
        (19.138, 1.54, 1.74399),
        (100.285, d13, None),
        (17.34, 4.13, 1.62041),
        (263.633, 2.14, None),  # 15
        (-21.523, 7.47, 1.84665),
        (16.714, 0.56, None),
        (44.341, 2.51, 1.71299),
        (-21.006, 0.35, None),
        (15.743, 2.69, 1.755),  # 20
        (-896.575, d21, None),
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
