"""Measuring lens, telecentric on both sides, 0.2x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 150.021  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (124.891, 12.0, 1.48749),  # 1
    (-68.541, 3.0, 1.62004),
    (-192.006, 120.0, None),
    (62.481, 7.0, 1.6968),
    (-81.461, 3.0, 1.64769),  # 5
    (-112.691, 5.9, None),
    (-72.237, 2.5, 1.65844),
    (66.46, 39.604, None),
    (-28.104, 1.3, 1.51742),
    (14.468, 4.1, None),  # 10
    (35.034, 1.5, 1.59551),
    (15.477, 6.3, 1.7432),
    (-32.728, 13.0, None),
    (41.016, 2.4, 1.6727),
    (12.68, 8.6, 1.51633),  # 15
    (-30.622, 33.17, None),  # 16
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
out["f_front"] = focal_length(build(ROWS[0:8]))
out["f_rear"] = focal_length(build(ROWS[8:16]))
print(json.dumps(out))
