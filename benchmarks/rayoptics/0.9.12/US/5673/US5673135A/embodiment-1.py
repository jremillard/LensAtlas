"""Scanning copier for flat panels, 1:1, NA 0.12, lenses and a mirror, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 599.998  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-4013.12, 90.0, 1.526214),  # 1
    (-655.92, 700.0, None),
    (-14455.47, 70.0, 1.729443),
    (-1406.74, 100.0, None),
    (-895.39, 40.0, 1.599644),  # 5
    (-3079.84, 380.0, None),
    (-2365.56, -380.0, "mirror"),
    (-3079.84, -40.0, 1.599644),
    (-895.39, -100.0, None),
    (-1406.74, -70.0, 1.729443),  # 10
    (-14455.47, -700.0, None),
    (-655.92, -90.0, 1.526214),
    (-4013.12, -599.998, None),  # 13
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
out["f1"] = focal_length(build(ROWS[0:2]))
out["f2"] = focal_length(build(ROWS[2:4]))
out["f3"] = focal_length(build(ROWS[4:6]))
print(json.dumps(out))
