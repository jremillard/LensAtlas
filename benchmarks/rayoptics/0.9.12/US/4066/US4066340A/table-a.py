"""Zoom lens, 13 elements, 0.449 to 1.798 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.023  # no value depends on it

POSITIONS = {  # d6, d11, d13, d25
    1: (0.03, 1.009, 0.07, 0.6502433),
    2: (0.641, 0.3, 0.168, 0.649232),
    3: (0.947, 0.091, 0.071, 0.6489245),
}


def rows(d6, d11, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (3.102, 0.075, 1.805),  # 1
        (1.499, 0.075, None),
        (1.62, 0.252, 1.603),
        (0.0, 0.005, None),
        (1.62, 0.252, 1.603),  # 5
        (0.0, d6, None),
        (3.764, 0.05, 1.713),
        (0.571, 0.167, None),
        (-0.722, 0.05, 1.622),
        (0.876, 0.132, 1.805),  # 10
        (-6.448, d11, None),
        (-0.867, 0.05, 1.784),
        (-2.201, d13, None),
        (1.399, 0.12, 1.691),
        (-1.745, 0.045, None),  # 15
        (0.0, 0.249, 1.517),
        (0.0, 0.09, None),
        (2.187, 0.105, 1.744),
        (-3.174, 0.025, None),
        (0.74, 0.12, 1.744),  # 20
        (0.0, 0.037, None),
        (-0.986, 0.349, 1.847),
        (0.574, 0.06, None),
        (1.692, 0.234, 1.735),
        (-0.593, d25, None),  # 25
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
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
