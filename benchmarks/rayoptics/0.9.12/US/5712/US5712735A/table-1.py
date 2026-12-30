"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 161.9  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (473.382, 23.0, 1.46799),  # 1
    (171.144, 6.0, None),
    (172.453, 29.0, 1.50855),
    (-246.006, 16.818, None),
    (148.803, 20.0, 1.50855),  # 5
    (-2656.033, 1.0, None),
    (230.632, 16.0, 1.46799),
    (102.96, 30.0, None),
    (-143.364, 18.0, 1.50855),
    (147.73, 223.179, None),  # 10
    (0.0, 145.0, 1.50855),
    (0.0, 20.0, None),
    (-394.591, -20.0, "mirror"),
    (0.0, -72.5, 1.50855),
    (0.0, 72.5, "mirror"),  # 15
    (0.0, 42.626, None),
    (81.489, 17.0, 1.46799),
    (-1339.728, 7.0, None),
    (-172.194, 11.0, 1.50855),
    (204.909, 4.3, None),  # 20
    (461.579, 23.8, 1.46799),
    (-142.095, 0.2, None),
    (55.322, 18.273, 1.50855),
    (40.925, 3.0, None),
    (53.59, 11.0, 1.46799),  # 25
    (849.726, 17.541, None),  # 26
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
