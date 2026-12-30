"""Telephoto lens, 14 elements, 180 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d17, d22
    1: (1e10, 2.86, 26.22, 24.35, 24.12),
    2: (430.68, 15.68, 13.4, 14.39, 34.07),
    3: (255.5, 26.93, 2.15, 4.13, 44.33),
}


def rows(d11, d16, d17, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (100.576, 8.18, 1.48749),  # 1
        (-110.539, 10.36, None),
        (-73.147, 2.0, 1.8),
        (221.575, 1.2, None),
        (110.193, 7.32, 1.497),  # 5
        (-89.131, 0.5, None),
        (78.003, 3.86, 1.84666),
        (296.657, 0.5, None),
        (61.55, 1.62, 1.834),
        (30.847, 8.28, 1.48749),  # 10
        (431.727, d11, None),
        (-419.085, 1.6, 1.7725),
        (54.622, 4.69, None),
        (-96.549, 1.6, 1.6516),
        (51.384, 4.43, 1.84666),  # 15
        (1016.285, d16, None),
        (0.0, d17, None),
        (41.749, 6.24, 1.713),
        (-474.707, 1.2, None),
        (59.897, 7.05, 1.497),  # 20
        (-45.125, 2.01, 1.56732),
        (24.855, d22, None),
        (-31.673, 2.5, 1.7725),
        (-38.796, 5.0, None),
        (53.811, 3.33, 1.63854),  # 25
        (93.387, 64.01, None),  # 26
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
