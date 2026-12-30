"""Telephoto lens, 16 elements, 135 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d18, d19, d21, d26
    1: (1e10, 3.6, 30.06, 0.99, 1.49, 20.33, 25.34),
    2: (333.39, 18.72, 14.94, 0.99, 1.49, 9.5, 36.17),
    3: (204.8, 32.66, 1.0, 0.99, 1.49, 0.99, 44.68),
}


def rows(d11, d16, d18, d19, d21, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (173.868, 7.98, 1.48749),  # 1
        (-76.348, 4.79, None),
        (-63.297, 1.8, 1.8061),
        (358.013, 1.0, None),
        (120.926, 7.44, 1.497),  # 5
        (-87.964, 0.5, None),
        (155.327, 3.15, 1.85026),
        (-2968.645, 0.5, None),
        (54.599, 1.39, 1.83481),
        (34.37, 8.79, 1.48749),  # 10
        (451.321, d11, None),
        (-209.457, 1.5, 1.7725),
        (55.859, 5.21, None),
        (-92.666, 2.2, 1.6516),
        (61.676, 4.85, 1.84666),  # 15
        (-389.649, d16, None),
        (634.438, 3.41, 1.60311),
        (-107.021, d18, None),
        (0.0, d19, None),
        (-393.543, 1.5, 1.53172),  # 20
        (187.526, d21, None),
        (47.021, 6.21, 1.72916),
        (-266.925, 0.28, None),
        (49.196, 7.61, 1.497),
        (-49.302, 1.6, 1.56732),  # 25
        (25.28, d26, None),
        (-37.909, 1.6, 1.60342),
        (-76.83, 0.25, None),
        (44.101, 3.16, 1.72916),
        (63.337, 46.5, None),  # 30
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
