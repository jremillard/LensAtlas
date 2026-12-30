"""Catadioptric lithography lens for 248 nm, 5 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 160.328  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (226.29, 20.0, 1.46799),  # 1
    (112.74, 12.0, None),
    (186.919, 28.0, 1.50855),
    (-267.368, 48.845, None),
    (203.766, 30.0, 1.50855),  # 5
    (-153.468, 2.0, None),
    (-235.2, 15.0, 1.46799),
    (105.304, 45.805, None),
    (-154.442, 18.0, 1.46799),
    (661.852, 128.795, None),  # 10
    (0.0, -85.5, "mirror"),
    (156.613, -24.0, 1.50855),
    (303.843, -34.0, None),
    (425.644, 34.0, "mirror"),
    (303.843, 24.0, 1.50855),  # 15
    (156.613, 85.5, None),
    (0.0, 20.0, 1.50855),
    (0.0, 60.0, None),
    (296.017, 20.0, 1.46799),
    (-3775.726, 8.5, None),  # 20
    (132.037, 20.0, 1.46799),
    (386.661, 80.662, None),
    (90.751, 16.727, 1.46799),
    (1020.086, 4.6, None),
    (-378.373, 11.0, 1.50855),  # 25
    (51.955, 0.4, None),
    (51.881, 19.0, 1.46799),
    (-402.49, 0.2, None),
    (66.487, 11.242, 1.46799),
    (383.884, 1.0, None),  # 30
    (580.0, 10.0, 1.50855),
    (39.378, 1.6, None),
    (43.274, 13.0, 1.46799),
    (514.049, 14.381, None),  # 34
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
