"""Relay lens for a rigid endoscope, natural size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 6.629  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (279.608, 5.017, 1.6968),  # 1
    (-31.85, 1.108, None),
    (8.248, 5.954, 1.6968),
    (-42.739, 1.654, 1.5927),
    (4.042, 6.982, None),  # 5
    (-4.001, 1.786, 1.78472),
    (67.283, 6.3513, 1.6968),
    (-8.302, 3.407, None),
    (-308.943, 4.477, 1.788),
    (-25.8713, 6.643, None),  # 10
    (25.8713, 4.477, 1.788),
    (308.943, 3.407, None),
    (8.302, 6.3513, 1.6968),
    (-67.283, 1.786, 1.78472),
    (4.001, 6.982, None),  # 15
    (-4.042, 1.654, 1.5927),
    (42.739, 5.954, 1.6968),
    (-8.248, 1.108, None),
    (31.85, 5.017, 1.6968),
    (-279.608, 6.629, None),  # 20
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
