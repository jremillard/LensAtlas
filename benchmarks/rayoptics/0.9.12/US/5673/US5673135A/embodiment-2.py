"""Scanning copier for flat panels, 1:1, NA 0.12, lenses and a mirror, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 569.997  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-2142.44, 90.0, 1.526214),  # 1
    (-590.59, 720.0, None),
    (0.0, 80.0, 1.526214),
    (-1663.1, 120.0, None),
    (-825.35, 60.0, 1.584217),  # 5
    (-1535.12, 330.0, None),
    (-2310.14, -330.0, "mirror"),
    (-1535.12, -60.0, 1.584217),
    (-825.35, -120.0, None),
    (-1663.1, -80.0, 1.526214),  # 10
    (0.0, -720.0, None),
    (-590.59, -90.0, 1.526214),
    (-2142.44, -569.997, None),  # 13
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
print(json.dumps(out))
