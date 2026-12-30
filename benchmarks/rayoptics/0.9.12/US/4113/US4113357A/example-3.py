"""Camera lens, 9 elements, 100 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16
    1: (22.208, 4.483, 13.50876),
    2: (24.541, 2.15, 13.50876),
}


def rows(d5, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (44.142, 1.167, 1.5168),  # 1
        (-61.667, 0.033, None),
        (29.157, 1.367, 1.50032),
        (-58.842, 1.167, 1.7495),
        (83.74, d5, None),  # 5
        (0.0, 0.8, 1.69895),
        (-14.985, 0.25, 1.5168),
        (15.833, 1.333, None),
        (-18.333, 0.333, 1.61266),
        (39.917, d10, None),  # 10
        (14.333, 2.767, 1.50032),
        (79.515, 18.6, None),
        (-6.995, 0.8, 1.76684),
        (-11.79, 0.067, None),
        (0.0, 1.7667, 1.51454),  # 15
        (-11.798, d16, None),  # 16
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
out["f"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:5]))
out["f_b"] = focal_length(build(table[5:10]))
out["f_c"] = focal_length(build(table[10:16]))
print(json.dumps(out))
