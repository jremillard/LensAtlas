"""Microscope relay lens, magnification 1, by Olympus. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 17.7569  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (80.631, 5.2, 1.60311),  # 1
    (-33.574, 2.7, 1.80518),
    (-86.478, 7.5, None),
    (20.316, 7.11, 1.744),
    (130.487, 2.97, 1.741),  # 5
    (14.935, 107.09, None),
    (-172.563, 3.24, 1.50847),
    (38.325, 5.72, None),
    (51.848, 7.51, 1.456),
    (-27.45, 3.04, 1.50847),  # 10
    (-39.564, 35.1631, None),
    (54.9349, 3.0, 1.48749),
    (278.88, 0.3359, None),
    (32.9209, 6.0, 1.72342),
    (-90.9349, 2.6, 1.7185),  # 15
    (25.9272, 150.5374, None),  # 16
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
out["f_pupil_relay"] = focal_length(build(ROWS[0:6]))
out["f_image_relay_1"] = focal_length(build(ROWS[6:11]))
out["f_image_relay_2"] = focal_length(build(ROWS[11:16]))
print(json.dumps(out))
