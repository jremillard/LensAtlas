"""Relay lens for a rigid endoscope, natural size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 13.5589  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-313.315, 0.565, 1.6968),  # 1
    (-14.584, 0.166, None),
    (11.667, 6.221, 1.6968),
    (-12.745, 1.866, 1.5927),
    (4.391, 5.416, None),  # 5
    (-3.994, 1.985, 1.78472),
    (-27.7571, 6.261, 1.6968),
    (-10.3197, 0.814, None),
    (-90.1319, 5.284, 1.788),
    (-17.155, 7.845, None),  # 10
    (17.155, 5.284, 1.788),
    (90.1319, 0.814, None),
    (10.3197, 6.261, 1.6968),
    (27.7571, 1.985, 1.78472),
    (3.994, 5.416, None),  # 15
    (-4.391, 1.866, 1.5927),
    (12.745, 6.221, 1.6968),
    (-11.667, 0.166, None),
    (14.584, 0.565, 1.6968),
    (313.315, 13.5589, None),  # 20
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
out["m"] = magnification(lens)
out["f_half"] = focal_length(build(ROWS[10:20]))
print(json.dumps(out))
