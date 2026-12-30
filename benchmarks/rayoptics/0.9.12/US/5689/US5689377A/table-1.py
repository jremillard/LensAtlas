"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (608.57, 40.0, 1.50138),  # 1
    (-535.784, 35.737, None),
    (-767.542, 15.0, 1.56019),
    (583.27, 137.394, None),
    (1932.142, 40.0, 1.50138),  # 5
    (-501.972, 223.395, None),
    (2599.069, 15.0, 1.56019),
    (491.076, 123.036, None),
    (883.255, 30.0, 1.56019),
    (-2160.911, 348.517, None),  # 10
    (-281.482, 15.0, 1.56019),
    (-3684.75, 70.0, None),
    (-441.367, -70.0, "mirror"),
    (-3684.75, -15.0, 1.56019),
    (-281.483, -348.517, None),  # 15
    (-2160.911, -30.0, 1.56019),
    (883.255, -123.036, None),
    (491.076, -15.0, 1.56019),
    (2599.068, -223.395, None),
    (-501.972, -40.0, 1.50138),  # 20
    (1932.142, -182.394, None),
    (-3884.731, -30.0, 1.56019),
    (1381.698, -0.1, None),
    (-391.241, -30.0, 1.50138),
    (352.648, -5.0, None),  # 25
    (340.12, -24.0, 1.56019),
    (-348.16, -11.2, None),
    (-6861.792, -24.0, 1.56019),
    (-490.913, -10.907, None),
    (-865.932, -30.0, 1.50138),  # 30
    (440.248, -3.766, None),
    (326.951, -35.0, 1.56019),
    (669.448, -0.1, None),
    (-490.606, -35.0, 1.50138),
    (3123.854, -672.921, None),  # 35
    (-681.761, -40.0, 1.56019),
    (8251.041, -8.0, None),
    (0.0, -8.0, None),
    (-596.576, -45.0, 1.56019),
    (-664.912, -1.26, None),  # 40
    (-276.06, -72.842, 1.50138),
    (-12512.845, -18.9, None),
    (523.686, -106.927, 1.56019),
    (728.219, -0.513, None),
    (-704.707, -33.464, 1.50138),  # 45
    (2768.356, -0.367, None),
    (-154.151, -69.82, 1.56019),
    (-131.256, -12.825, None),
    (-148.97, -44.938, 1.56019),
    (-1416.567, -4.2, None),  # 50
    (1306.088, -22.68, 1.56019),
    (-6140.209, -1.92, None),
    (-1077.774, -30.41, 1.56019),
    (-604.397, -2.252, None),
    (-326.875, -29.808, 1.56019),  # 55
    (-5403.63, -15.0, None),  # 56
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
