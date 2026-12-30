"""Zoom copying lens, 239 to 252 mm F/5.6, magnification 0.64 to 1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (21.41, 322.341),
    2: (5.3, 455.38),
    3: (14.72, 527.592),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (60.078, 7.49, 1.691),  # 1
        (82.0, 8.15, 1.54072),
        (41.5, 4.56, None),
        (64.838, 10.62, 1.6516),
        (116.372, 12.63, None),  # 5
        (-106.775, 6.41, 1.62041),
        (-56.405, 3.64, None),
        (-40.196, 8.83, 1.60342),
        (-900.0, 11.09, 1.6779),
        (-52.2, d10, None),  # 10
        (-85.349, 8.84, 1.7495),
        (-53.858, 5.47, None),
        (-52.2, 5.0, 1.7859),
        (-112.397, d14, None),  # 14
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
out["f_first"] = focal_length(build(table[0:10]))
out["f_second"] = focal_length(build(table[10:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["object_3"] = None  # this program cannot calculate it
print(json.dumps(out))
