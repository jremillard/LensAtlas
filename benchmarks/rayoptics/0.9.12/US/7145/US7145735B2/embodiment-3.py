"""Macro lens, 14 elements, 180 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d18, d19, d24, d29
    1: (1e10, 0.23, 18.39, 33.99, 11.91, 67.738),
    2: (411.12, 8.68, 9.95, 16.69, 29.21, 67.738),
    3: (236.62, 17.13, 1.5, 7.99, 37.91, 67.738),
}


def rows(d13, d18, d19, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (303.378, 6.0, 1.51633),  # 1
        (-100.037, 0.2, None),
        (92.365, 5.12, 1.497),
        (-662.541, 2.15, None),
        (-120.011, 2.7, 1.834),  # 5
        (634.975, 0.2, None),
        (93.884, 4.5, 1.497),
        (985.781, 21.72, None),
        (57.309, 2.5, 1.84666),
        (38.196, 0.54, None),  # 10
        (42.54, 5.65, 1.60311),
        (-225.872, 2.0, None),
        (0.0, d13, None),
        (-729.521, 1.8, 1.83481),
        (33.568, 4.02, None),  # 15
        (-67.338, 1.6, 1.66672),
        (32.442, 4.52, 1.84666),
        (-712.77, d18, None),
        (0.0, d19, None),
        (-75.809, 2.8, 1.7725),  # 20
        (-64.772, 0.15, None),
        (293.088, 6.0, 1.713),
        (-35.012, 2.0, 1.60342),
        (-212.822, d24, None),
        (0.0, 11.36, None),  # 25
        (-50.101, 3.0, 1.84666),
        (-73.782, 0.15, None),
        (92.464, 4.0, 1.713),
        (266.314, d29, None),  # 29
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
