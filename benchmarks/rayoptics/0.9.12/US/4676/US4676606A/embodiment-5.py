"""Relay lens for a rigid endoscope, natural size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 9.4556  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.843, 1.6968),  # 1
    (-11.657, 0.511, None),
    (19.494, 4.611, 1.6968),
    (-23.2315, 1.281, 1.5927),
    (5.245, 7.711, None),  # 5
    (-5.987, 1.383, 1.78472),
    (-27.5298, 4.918, 1.6968),
    (-10.0528, 2.586, None),
    (66.31, 3.459, 1.788),
    (-33.906, 10.256, None),  # 10
    (33.906, 3.459, 1.788),
    (-66.31, 2.586, None),
    (10.0528, 4.918, 1.6968),
    (27.5298, 1.383, 1.78472),
    (5.987, 7.711, None),  # 15
    (-5.245, 1.281, 1.5927),
    (23.2315, 4.611, 1.6968),
    (-19.494, 0.511, None),
    (11.657, 3.843, 1.6968),
    (0.0, 9.4556, None),  # 20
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
