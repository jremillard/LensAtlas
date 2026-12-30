"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 32
EPD = 1.0  # no value depends on it
DISTANCE = 206.194  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-730.441, 30.0, 1.56019),  # 1
    (-302.928, 4.657, None),
    (265.869, 40.0, 1.56019),
    (305.215, 373.987, None),
    (0.0, 190.0, 1.56019),  # 5
    (0.0, 35.128, None),
    (-194.144, 20.0, 1.56019),
    (-1440.408, 94.762, None),
    (-387.896, -94.762, "mirror"),
    (-1440.408, -20.0, 1.56019),  # 10
    (-194.144, -35.128, None),
    (0.0, -190.0, 1.56019),
    (0.0, -236.433, None),
    (-607.213, -35.0, 1.50138),
    (430.362, -5.0, None),  # 15
    (670.375, -20.0, 1.56019),
    (888.244, -44.811, None),
    (-299.512, -15.0, 1.56019),
    (-214.161, -148.534, None),
    (-485.84, -20.0, 1.56019),  # 20
    (-207.182, -5.0, None),
    (-209.67, -35.0, 1.50138),
    (551.618, -491.952, None),
    (4130.37, -45.6, 1.56019),
    (362.364, -12.0, None),  # 25
    (248.616, -17.1, 1.56019),
    (662.143, -0.57, None),
    (-706.743, -30.0, 1.56019),
    (-422.409, -10.0, None),
    (-481.701, -45.985, 1.50138),  # 30
    (1521.7, -265.591, None),
    (0.0, -10.919, None),
    (-7977.613, -60.0, 1.56019),
    (574.523, -1.368, None),
    (-4657.727, -47.88, 1.56019),  # 35
    (716.625, -0.684, None),
    (-277.94, -52.0, 1.50138),
    (3179.88, -10.32, None),
    (667.602, -20.0, 1.56019),
    (-468.367, -0.684, None),  # 40
    (-209.087, -57.0, 1.50138),
    (7010.9, -4.17, None),
    (1426.6, -20.0, 1.56019),
    (-180.418, -4.8, None),
    (-208.577, -44.4, 1.50138),  # 45
    (712.163, -0.684, None),
    (-207.093, -68.4, 1.56019),
    (-213.466, -4.8, None),
    (-172.836, -82.08, 1.50138),
    (1159.26, -15.333, None),  # 50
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
