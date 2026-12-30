"""Relay lens for a rigid endoscope, natural size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 4.9803  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-16.589, 3.733, 1.6968),  # 1
    (-12.559, 5.447, None),
    (8.1, 5.632, 1.6968),
    (0.0, 1.864, 1.71736),
    (5.4674, 9.899, None),  # 5
    (-3.474, 1.864, 1.71736),
    (0.0, 5.632, 1.6968),
    (-8.1, 0.498, None),
    (-238.045, 2.987, 1.6968),
    (-19.919, 7.466, None),  # 10
    (19.919, 2.987, 1.6968),
    (238.045, 0.498, None),
    (8.1, 5.632, 1.6968),
    (0.0, 1.864, 1.71736),
    (3.474, 9.899, None),  # 15
    (-5.4674, 1.864, 1.71736),
    (0.0, 5.632, 1.6968),
    (-8.1, 5.447, None),
    (12.559, 3.733, 1.6968),
    (16.589, 4.9803, None),  # 20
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
