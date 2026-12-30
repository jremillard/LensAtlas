"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 55.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (453.955, 20.0, 1.50855),  # 1
    (-169.744, 3.0, None),
    (-462.348, 29.0, 1.50855),
    (197.498, 331.069, None),
    (3251.302, 20.0, 1.50855),  # 5
    (351.924, 24.484, None),
    (-148.313, 20.0, 1.50855),
    (-145.908, 75.383, None),
    (1165.673, 30.0, 1.50855),
    (-255.389, 4.0, None),  # 10
    (-336.804, 27.0, 1.46799),
    (305.312, 3.0, None),
    (350.192, 31.0, 1.50855),
    (-431.917, 11.987, None),
    (0.0, 216.0, 1.50855),  # 15
    (0.0, 15.0, None),
    (-204.923, 25.0, 1.50855),
    (-634.284, 4.2, None),
    (-419.364, -4.2, "mirror"),
    (-634.284, -25.0, 1.50855),  # 20
    (-204.923, -15.0, None),
    (0.0, -116.0, 1.50855),
    (0.0, 98.0, "mirror"),
    (0.0, 3.989, None),
    (152.202, 28.0, 1.46799),  # 25
    (-329.93, 5.0, None),
    (-207.876, 17.0, 1.50855),
    (356.057, 0.3, None),
    (200.603, 15.5, 1.46799),
    (-340.783, 0.4, None),  # 30
    (57.413, 25.5, 1.46799),
    (1411.592, 3.0, None),
    (2276.589, 12.9, 1.50855),
    (34.616, 5.412, None),
    (42.071, 27.7, 1.46799),  # 35
    (1437.73, 12.0, None),  # 36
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
