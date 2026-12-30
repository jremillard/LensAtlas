"""Converter lens, 4 elements, -58.461 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = -24.596  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (86.954, 0.9, 1.78797),  # 1
    (32.07, 2.4, 1.59507),
    (-11.833, 0.1, None),
    (-17.677, 0.9, 1.90265),
    (-278.925, 1.5, None),  # 5
    (-8.754, 0.9, 1.77279),
    (-12.416, 31.44, None),  # 7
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
out["f_group_1"] = focal_length(build(ROWS[0:3]))
out["f_group_2"] = focal_length(build(ROWS[3:5]))
out["f_group_3"] = focal_length(build(ROWS[5:7]))
print(json.dumps(out))
