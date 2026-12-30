"""Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d19
    1: (3718.8, 43.7, 190.9381),
    2: (3717.2, 18.04, 226.6935),
    3: (3715.5, 2.0, 263.1674),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (84.11185, 3.8, 1.834),  # 1
        (46.7579, 6.72, None),
        (76.26586, 3.8, 1.834),
        (66.02314, 12.15, None),
        (-161.72941, 3.8, 1.713),  # 5
        (164.16688, 0.3, None),
        (82.55982, 8.0, 1.726179),
        (-1955.58972, d8, None),
        (177.77296, 6.0, 1.713),
        (-440.77802, 0.3, None),  # 10
        (79.09526, 5.0, 1.554694),
        (230.48676, 21.56, None),
        (0.0, 4.87, None),
        (-68.37233, 3.8, 1.820979),
        (131.34733, 5.85, None),  # 15
        (-139.94204, 7.06, 1.713),
        (-76.61984, 0.3, None),
        (282.31775, 8.0, 1.612013),
        (-65.60355, d19, None),  # 19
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
