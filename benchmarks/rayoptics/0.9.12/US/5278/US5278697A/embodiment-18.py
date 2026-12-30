"""Zoom copying lens, 201 to 212 mm F/6.3, magnification 0.64 to 1.414. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d13
    1: (2.023, 16.191, 16.191, 2.023, 455.562),
    2: (0.538, 17.676, 17.676, 0.538, 383.12),
    3: (3.0, 15.214, 15.214, 3.0, 290.577),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-110.25, 2.0, 1.6545),  # 1
        (-722.05, d2, None),
        (129.63, 8.23, 1.67),
        (-180.06, 0.3, None),
        (42.48, 12.27, 1.5814),  # 5
        (34.04, d6, None),
        (0.0, d7, None),
        (-34.04, 12.27, 1.5814),
        (-42.48, 0.3, None),
        (180.06, 8.23, 1.67),  # 10
        (-129.63, d11, None),
        (722.05, 2.0, 1.6545),
        (110.25, d13, None),  # 13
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
out["f_first"] = focal_length(build(table[0:2]))
out["f_front"] = focal_length(build(table[2:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
