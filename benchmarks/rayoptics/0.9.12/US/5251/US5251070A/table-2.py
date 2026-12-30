"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 71.91  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-331.269, 20.0, 1.46799),  # 1
    (247.759, 4.0, None),
    (242.788, 32.0, 1.50855),
    (-149.834, 16.818, None),
    (381.244, 20.0, 1.50855),  # 5
    (-251.08, 1.0, None),
    (181.255, 16.0, 1.46799),
    (111.725, 30.0, None),
    (-116.618, 18.0, 1.50855),
    (374.749, 50.0, None),  # 10
    (0.0, 20.0, 1.50855),
    (0.0, 70.0, None),
    (0.0, 20.0, 1.50855),
    (0.0, 90.0, None),
    (0.0, 20.0, 1.50855),  # 15
    (0.0, 94.0, None),
    (0.0, 20.0, 1.50855),
    (0.0, 75.435, None),
    (-161.3, 22.0, 1.50855),
    (-184.047, 2.0, None),  # 20
    (-414.28, -2.0, "mirror"),
    (-184.047, -22.0, 1.50855),
    (-161.3, -75.435, None),
    (0.0, 64.691, "mirror"),
    (72.301, 17.0, 1.46799),  # 25
    (150.614, 11.0, None),
    (-159.386, 11.0, 1.50855),
    (7177.924, 3.3, None),
    (161.829, 13.8, 1.46799),
    (-197.51, 0.2, None),  # 30
    (124.113, 11.096, 1.50855),
    (33.879, 1.0, None),
    (34.202, 19.0, 1.46799),
    (196.355, 1.2, None),
    (92.275, 12.8, 1.46799),  # 35
    (310.07, 17.381, None),  # 36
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
