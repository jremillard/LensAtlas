"""Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d19
    1: (3719.0, 43.62, 190.9507),
    2: (3717.7, 18.01, 226.722),
    3: (3716.4, 2.0, 263.2209),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (83.97432, 3.8, 1.806),  # 1
        (46.70251, 6.68, None),
        (75.47414, 3.8, 1.806),
        (64.1665, 12.31, None),
        (-167.19973, 3.8, 1.713),  # 5
        (165.96583, 0.3, None),
        (81.10987, 8.0, 1.701215),
        (-2448.18779, d8, None),
        (171.65234, 6.0, 1.713),
        (-474.39115, 0.3, None),  # 10
        (79.41413, 5.0, 1.542414),
        (235.59711, 21.32, None),
        (0.0, 4.92, None),
        (-67.96841, 3.8, 1.795407),
        (128.02032, 5.96, None),  # 15
        (-140.50475, 7.1, 1.713),
        (-76.51524, 0.3, None),
        (268.32473, 8.0, 1.595464),
        (-65.75338, d19, None),  # 19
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
