"""Lithography lens for 5:1 reduction, NA 0.35, all fused silica, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 648.3731  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (378.90958, 15.24, 1.469617),  # 1
    (-533.82418, 0.0, None),
    (156.33954, 15.24, 1.469617),
    (930.81094, 0.0, None),
    (83.71586, 45.3136, 1.469617),  # 5
    (46.71822, 17.78, None),
    (-131.52628, 7.62, 1.469617),
    (262.19658, 36.03244, None),
    (-54.98338, 6.14934, 1.469617),
    (-76.78928, 2.54, None),  # 10
    (644.81202, 31.75, 1.469617),
    (-117.7671, 0.0, None),
    (470.2429, 50.8, 1.469617),
    (-305.99634, 2.54, None),
    (122.77344, 31.75, 1.469617),  # 15
    (-357.77932, 1.27, None),
    (101.092, 16.51, 1.469617),
    (285.12516, 23.46706, None),
    (46.97476, 6.35, 1.469617),
    (36.0426, 22.987, None),  # 20
    (-56.25592, 3.81, 1.469617),
    (-116.9543, 15.24, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
