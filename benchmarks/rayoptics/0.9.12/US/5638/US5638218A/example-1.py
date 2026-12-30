"""Lithography lens with a mirror for 248 nm, 1:4, NA 0.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 79.555  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (544.104, 29.993, 1.50855),  # 1
    (-690.348, 220.022, None),
    (163.698, 28.363, 1.50855),
    (-1454.029, 0.1, None),
    (479.752, 11.55, 1.50855),  # 5
    (135.085, 70.23, None),
    (-162.959, 9.136, 1.50855),
    (-1100.629, 67.991, None),
    (914.175, 30.0, 1.50855),
    (-168.863, 3.853, None),  # 10
    (-151.767, 20.691, 1.50855),
    (-255.538, 2.0, None),
    (0.0, 130.0, 1.50855),
    (0.0, 12.0, None),
    (-315.267, -12.0, "mirror"),  # 15
    (0.0, -77.0, 1.50855),
    (0.0, 77.0, "mirror"),
    (0.0, 7.24, None),
    (-210.907, 8.0, 1.50855),
    (-277.733, 0.15, None),  # 20
    (118.648, 12.824, 1.50855),
    (862.345, 0.652, None),
    (74.314, 23.151, 1.50855),
    (55.31, 3.95, None),
    (76.333, 11.187, 1.50855),  # 25
    (-3320.501, 5.0, None),  # 26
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
