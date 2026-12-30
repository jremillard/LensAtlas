"""Projection lens with a long working distance, 9 elements, 27.19 mm, 50 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1322.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (52.7, 4.0, 1.7847),  # 1
    (-354.95, 0.2, None),
    (217.809, 2.5, 1.717),
    (22.36, 14.7, None),
    (42.07, 3.0, 1.6779),  # 5
    (21.047, 65.1, None),
    (-130.413, 6.3, 1.62041),
    (-42.4, 10.0, None),
    (-173.84, 4.0, 1.744),
    (50.25, 10.0, 1.50032),  # 10
    (-67.38, 3.0, None),
    (311.42, 7.5, 1.50032),
    (-40.393, 2.4, 1.744),
    (-242.51, 0.8, None),
    (74.129, 5.2, 1.62041),  # 15
    (-123.061, 82.96, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:4]))
out["f2"] = focal_length(build(ROWS[4:6]))
lens = build(ROWS, distance=DISTANCE)
out["image_distance"] = focus(lens)
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
