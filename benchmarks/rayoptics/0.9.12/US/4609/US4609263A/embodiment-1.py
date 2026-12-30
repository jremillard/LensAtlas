"""Telephoto lens, 9 elements, 97.67 to 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d16
    1: (18.1, 28.04, 31.58844),
    2: (20.07, 24.24, 33.4155),
    3: (23.83, 16.61, 37.11312),
}


def rows(d8, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (55.137, 10.0, 1.497),  # 1
        (-349.044, 0.094, None),
        (46.911, 6.54, 1.617),
        (157.291, 2.9, None),
        (-1163.011, 2.86, 1.65412),  # 5
        (32.019, 2.83, None),
        (38.354, 5.56, 1.497),
        (100.488, d8, None),
        (468.523, 4.33, 1.72151),
        (-51.635, 1.67, 1.52682),  # 10
        (27.53, d11, None),
        (52.521, 4.06, 1.788),
        (-44.409, 1.58, None),
        (-39.585, 1.39, 1.60342),
        (19.976, 3.89, 1.6779),  # 15
        (128.936, d16, None),  # 16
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
out["f_middle"] = focal_length(build(table[8:11]))
out["f_rear"] = focal_length(build(table[11:16]))
print(json.dumps(out))
