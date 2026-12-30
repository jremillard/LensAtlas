"""Zoom lens, 12 elements, 72.096 to 204 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d19
    1: (4.7959, 33.0461, 3.9517, 26.7648, 39.831097),
    2: (30.1988, 15.4595, 15.6761, 21.0836, 45.511298),
    3: (58.7508, 2.6964, 14.0682, 0.5084, 66.087886),
}


def rows(d5, d10, d13, d16, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (254.178, 2.4, 1.80458),  # 1
        (94.719, 5.35, 1.5168),
        (-299.845, 0.1, None),
        (61.442, 4.85, 1.5168),
        (262.882, d5, None),  # 5
        (-88.504, 1.8, 1.6968),
        (33.819, 2.85, 1.80458),
        (81.745, 2.8, None),
        (-32.985, 2.0, 1.713),
        (-45.471, d10, None),  # 10
        (-301.015, 3.7, 1.48749),
        (-32.73, 2.3, 1.6727),
        (-35.412, d13, None),
        (37.99, 5.0, 1.6228),
        (-32.278, 1.8, 1.75692),  # 15
        (1304.296, d16, None),
        (103.084, 3.5, 1.69895),
        (-41.273, 1.7, 1.744),
        (35.389, d19, None),  # 19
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
