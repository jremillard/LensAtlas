"""Zoom copying lens, 189 mm F/6.7, magnification 0.64 to 1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10
    1: (10.9, 405.469),
    2: (2.97, 351.132),
    3: (15.93, 250.831),
}


def rows(d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (40.353, 7.23, 1.713),  # 1
        (159.749, 3.32, None),
        (-234.289, 3.21, 1.60342),
        (36.665, 10.52, None),
        (-268.326, 1.69, 1.54072),  # 5
        (708.134, 1.13, None),
        (104.335, 4.95, 1.6968),
        (-88.637, d8, None),
        (209.911, 2.0, 1.51633),
        (96.939, d10, None),  # 10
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
out["f_first"] = focal_length(build(table[0:8]))
out["f_second"] = focal_length(build(table[8:10]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
