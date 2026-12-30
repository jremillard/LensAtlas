"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 32
EPD = 1.0  # no value depends on it
DISTANCE = 173.32  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (581.368, 30.0, 1.56019),  # 1
    (-391.135, 11.36, None),
    (924.6, 20.0, 1.56019),
    (269.179, 0.746, None),
    (175.001, 40.0, 1.56019),  # 5
    (241.476, 70.301, None),
    (0.0, 180.0, 1.56019),
    (0.0, 254.826, None),
    (-207.288, 20.0, 1.56019),
    (-797.747, 97.963, None),  # 10
    (-393.36, -97.963, "mirror"),
    (-797.747, -20.0, 1.56019),
    (-207.288, -254.826, None),
    (0.0, -180.0, 1.56019),
    (0.0, -16.169, None),  # 15
    (-700.885, -35.0, 1.56019),
    (722.684, -83.129, None),
    (-514.396, -15.0, 1.56019),
    (-240.329, -60.245, None),
    (-919.66, -35.0, 1.56019),  # 20
    (352.479, -491.844, None),
    (-4123.923, -40.0, 1.50138),
    (355.068, -15.767, None),
    (193.083, -17.1, 1.56019),
    (651.781, -4.199, None),  # 25
    (-3560.029, -45.6, 1.50138),
    (435.428, -10.02, None),
    (-325.006, -45.6, 1.50138),
    (2283.31, -12.525, None),
    (677.099, -50.0, 1.56019),  # 30
    (-327.839, -52.774, None),
    (0.0, -62.953, None),
    (897.654, -57.0, 1.56019),
    (344.802, -1.14, None),
    (-393.74, -39.9, 1.50138),  # 35
    (1030.22, -0.57, None),
    (-259.99, -40.0, 1.50138),
    (-1505.829, -8.0, None),
    (3309.44, -17.0, 1.56019),
    (-396.541, -0.57, None),  # 40
    (-170.438, -47.5, 1.50138),
    (3070.94, -3.14, None),
    (1740.29, -17.0, 1.56019),
    (-156.254, -2.0, None),
    (-162.182, -40.0, 1.50138),  # 45
    (-914.393, -0.57, None),
    (-152.174, -57.0, 1.56019),
    (-63.377, -2.85, None),
    (-65.057, -68.4, 1.56019),
    (-615.935, -11.333, None),  # 50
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
