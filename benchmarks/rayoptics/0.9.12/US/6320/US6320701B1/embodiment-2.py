"""Zoom lens, 11 elements, 5.19 to 49.81 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21, d23
    1: (1.54, 28.82, 4.19, 0.62, 5.815221),
    2: (28.32, 2.04, 4.81, 0.0, 5.815055),
}


def rows(d5, d10, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (75.79, 2.4, 1.84665),  # 1
        (35.216, 9.73, 1.5168),
        (-281.314, 0.2, None),
        (34.092, 5.61, 1.7725),
        (147.899, d5, None),  # 5
        (-527.962, 1.0, 1.804),
        (8.946, 4.19, None),
        (-60.493, 1.0, 1.51823),
        (9.475, 3.52, 1.84665),
        (27.891, d10, None),  # 10
        (0.0, 1.2, None),
        (480.683, 2.78, 1.74399),
        (-40.854, d13, None),
        (12.75, 4.8, 1.60738),
        (-71.065, 0.89, None),  # 15
        (-23.499, 7.49, 1.84665),
        (15.157, 0.73, None),
        (47.588, 2.54, 1.71299),
        (-17.019, 0.4, None),
        (12.029, 2.83, 1.63854),  # 20
        (110.783, d21, None),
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
