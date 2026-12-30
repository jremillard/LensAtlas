"""Camera lens, 9 elements, 40 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d13
    1: (1e10, 12.5, 1.2),
    2: (78.806, 12.3875, 16.3191),
    3: (38.449, 12.5, 31.2385),
}


def rows(d3, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (26.4826, 1.85, 1.744),  # 1
        (13.5172, 3.35, 1.78472),
        (13.7673, d3, None),
        (37.3029, 6.1, 1.7725),
        (-17.7447, 1.5, 1.54814),  # 5
        (2349.4438, 2.5, None),
        (0.0, 7.2, None),
        (-24.6368, 1.4, 1.74077),
        (49.4961, 1.7, None),
        (-44.0723, 3.3, 1.6516),  # 10
        (-21.6733, 0.24, None),
        (56.9313, 3.9, 1.741),
        (-36.289, d13, None),
        (-331.4266, 1.6, 1.7725),
        (39.0571, 1.0, None),  # 15
        (57.2603, 3.6, 1.54814),
        (-58.836, 39.816906, None),  # 17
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
