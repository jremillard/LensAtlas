"""Zoom copying lens, 201 to 213 mm F/8, magnification 0.64 to 1.414. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d13
    1: (3.542, 14.101, 14.101, 3.542, 447.557),
    2: (1.658, 15.043, 15.043, 1.658, 375.735),
    3: (4.789, 13.477, 13.477, 4.789, 281.188),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-116.89, 3.0, 1.6545),  # 1
        (-618.28, d2, None),
        (138.82, 22.71, 1.6583),
        (-178.19, 1.74, None),
        (50.61, 14.2, 1.5814),  # 5
        (39.51, d6, None),
        (0.0, d7, None),
        (-39.51, 14.2, 1.5814),
        (-50.61, 1.74, None),
        (178.19, 22.71, 1.6583),  # 10
        (-138.82, d11, None),
        (618.28, 3.0, 1.6545),
        (116.89, d13, None),  # 13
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
