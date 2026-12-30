"""Endoscope objective with a movable lens for far and near, 2.5483 and 2.4206 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.12  # no value depends on it

POSITIONS = {  # d7, d10
    1: (1.2, 1.757),
    2: (0.29, 2.667),
}


def rows(d7, d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4, 1.883),  # 1
        (1.055, 0.33, None),
        (2.86, 1.3, 1.80518),
        (6.23, 0.06, None),
        (0.0, 0.04, None),  # 5
        (0.0, 1.1, 1.713),
        (-1.742, d7, None),
        (0.0, 1.4, 1.713),
        (-1.901, 0.5, 1.80518),
        (-4.756, d10, None),  # 10
        (0.0, 4.8, 1.55919),
        (0.0, 0.0, None),  # 12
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_front"] = focal_length(build(table[0:7]))
out["f_back"] = focal_length(build(table[7:10]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
