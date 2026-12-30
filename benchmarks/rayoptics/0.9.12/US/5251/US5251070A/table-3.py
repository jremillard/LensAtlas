"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 85.91  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-694.027, 23.0, 1.50855),  # 1
    (184.154, 7.0, None),
    (200.697, 29.0, 1.46799),
    (-164.649, 170.247, None),
    (-613.671, 16.0, 1.46799),  # 5
    (177.239, 33.0, None),
    (-91.491, 28.0, 1.46799),
    (-104.633, 154.707, None),
    (852.687, 30.0, 1.50855),
    (-282.186, 80.0, None),  # 10
    (0.0, 20.0, 1.50855),
    (0.0, 125.0, None),
    (0.0, 20.0, 1.50855),
    (0.0, 86.0, None),
    (-219.923, 20.0, 1.50855),  # 15
    (-706.69, 5.0, None),
    (-377.539, -5.0, "mirror"),
    (-706.69, -20.0, 1.50855),
    (-219.923, -86.0, None),
    (0.0, 80.126, "mirror"),  # 20
    (81.237, 17.0, 1.46799),
    (-4495.256, 4.0, None),
    (-168.107, 12.0, 1.50855),
    (511.018, 5.0, None),
    (-2867.36, 14.0, 1.46799),  # 25
    (-147.91, 1.3, None),
    (45.917, 24.096, 1.50855),
    (30.175, 3.0, None),
    (36.392, 18.0, 1.46799),
    (369.346, 14.381, None),  # 30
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
