"""Viewfinder with relay lens for a reflex camera, magnification 0.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (95.0, 7.4, 1.56883),  # 1
    (0.0, 0.0, None),
    (0.0, 115.862, 1.56883),
    (0.0, 1.5, None),
    (13.727, 2.737, 1.72916),  # 5
    (-36.947, 2.48, None),
    (-10.8, 1.5, 1.8),
    (24.042, 2.362, None),
    (-12.075, 3.664, 1.72916),
    (-11.438, 0.2, None),  # 10
    (-499.826, 2.988, 1.7725),
    (-22.994, 0.2, None),
    (30.525, 4.525, 1.7725),
    (-25.971, 5.141, None),
    (-12.499, 2.74, 1.69162),  # 15
    (40.483, 4.526, None),
    (-71.739, 5.403, 1.7725),
    (-15.088, 11.705, None),
    (-108.597, 3.193, 1.8),
    (-32.221, 0.368, None),  # 20
    (45.671, 1.0, 1.80518),
    (15.863, 2.181, None),
    (53.767, 3.748, 1.79999),
    (-47.346, 13.097, None),
    (-46.843, 4.742, 1.79999),  # 25
    (-13.473, 1.0, 1.73435),
    (-20.933, 0.0, None),  # 27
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


out = {}
out["f_relay"] = focal_length(build(ROWS[4:18]))
out["f_magnifier"] = focal_length(build(ROWS[18:27]))
out["f_relay_negative"] = focal_length(build(ROWS[14:16]))
out["f_magnifier_negative"] = focal_length(build(ROWS[20:22]))
print(json.dumps(out))
