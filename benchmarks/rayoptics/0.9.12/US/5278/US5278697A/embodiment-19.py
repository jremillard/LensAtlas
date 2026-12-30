"""Zoom copying lens, 177 to 200 mm F/8, magnification 0.5 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d13
    1: (6.337, 8.615, 8.615, 6.337, 503.109),
    2: (2.729, 12.223, 12.223, 2.729, 370.401),
    3: (6.337, 8.615, 8.615, 6.337, 237.768),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-81.54, 3.0, 1.5955),  # 1
        (-5204.81, d2, None),
        (107.42, 9.0, 1.6031),
        (-110.93, 0.3, None),
        (36.8, 7.98, 1.62),  # 5
        (30.41, d6, None),
        (0.0, d7, None),
        (-30.41, 7.98, 1.62),
        (-36.8, 0.3, None),
        (110.93, 9.0, 1.6031),  # 10
        (-107.42, d11, None),
        (5204.81, 3.0, 1.5955),
        (81.54, d13, None),  # 13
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
