"""Macro lens, 14 elements, 180 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d18, d19, d24, d29
    1: (1e10, 0.33, 18.34, 35.25, 14.81, 67.582),
    2: (414.85, 8.76, 9.91, 19.76, 30.3, 67.582),
    3: (240.13, 17.17, 1.5, 12.25, 37.81, 67.582),
}


def rows(d13, d18, d19, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (279.106, 6.0, 1.51633),  # 1
        (-99.049, 0.2, None),
        (93.658, 4.96, 1.497),
        (-979.683, 2.15, None),
        (-119.311, 2.7, 1.834),  # 5
        (523.655, 0.2, None),
        (93.917, 4.5, 1.497),
        (3660.587, 22.1, None),
        (57.65, 2.5, 1.84666),
        (38.307, 0.51, None),  # 10
        (42.158, 5.76, 1.60311),
        (-236.071, 2.0, None),
        (0.0, d13, None),
        (-421.078, 1.8, 1.83481),
        (33.076, 4.03, None),  # 15
        (-69.51, 1.6, 1.66672),
        (31.362, 4.65, 1.84666),
        (-866.687, d18, None),
        (0.0, d19, None),
        (-104.897, 2.8, 1.7725),  # 20
        (-77.003, 0.15, None),
        (189.551, 6.0, 1.713),
        (-36.758, 2.0, 1.60342),
        (-304.941, d24, None),
        (0.0, 11.36, None),  # 25
        (-52.559, 3.0, 1.84666),
        (-83.498, 0.15, None),
        (102.587, 4.0, 1.713),
        (292.027, d29, None),  # 29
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
out["bf_2"] = focus(lens)
out["m2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
out["m3"] = magnification(lens)
print(json.dumps(out))
