"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 51.91  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-223.371, 20.0, 1.46799),  # 1
    (232.874, 6.0, None),
    (257.055, 32.0, 1.50855),
    (-146.386, 16.818, None),
    (376.776, 20.0, 1.50855),  # 5
    (-188.26, 1.0, None),
    (131.915, 16.0, 1.46799),
    (100.367, 30.0, None),
    (-122.526, 18.0, 1.50855),
    (182.282, 50.0, None),  # 10
    (0.0, 20.0, 1.50855),
    (0.0, 70.0, None),
    (0.0, 20.0, 1.50855),
    (0.0, 90.0, None),
    (0.0, 20.0, 1.50855),  # 15
    (0.0, 94.0, None),
    (0.0, 20.0, 1.50855),
    (0.0, 75.435, None),
    (-392.66, -75.435, "mirror"),
    (0.0, 64.691, "mirror"),  # 20
    (72.1, 17.0, 1.46799),
    (329.873, 9.0, None),
    (-239.781, 11.0, 1.50855),
    (91.969, 5.3, None),
    (166.797, 13.8, 1.46799),  # 25
    (-374.866, 0.2, None),
    (93.741, 11.096, 1.50855),
    (40.662, 1.0, None),
    (40.807, 19.0, 1.46799),
    (-181.965, 1.2, None),  # 30
    (104.781, 12.8, 1.46799),
    (148.726, 17.381, None),  # 32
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
