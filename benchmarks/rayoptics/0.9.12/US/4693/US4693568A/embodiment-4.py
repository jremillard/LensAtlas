"""Endoscope relay of glass rods, 100 mm from image to image. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 3.2205  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (17.698, 25.0, 1.51633),  # 1
    (-7.02, 3.23, None),
    (-4.615, 16.13, 1.64769),
    (0.0, 1.613, 1.72916),
    (-14.172, 1.613, None),  # 5
    (14.172, 1.613, 1.72916),
    (0.0, 16.13, 1.64769),
    (4.615, 3.23, None),
    (7.02, 25.0, 1.51633),
    (-17.698, 3.2205, None),  # 10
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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
out["magnification"] = magnification(lens)
out["f_half"] = focal_length(build(ROWS[1:5], front=1.51633))
print(json.dumps(out))
