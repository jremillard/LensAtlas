"""Zoom projection lens F/1.3 with a short afocal zoom attachment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.051  # no value depends on it

POSITIONS = {  # d2, d4, d14
    1: (2.876, 0.218, 0.5352),
    2: (0.196, 2.898, 0.5428),
}


def rows(d2, d4, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-2.615, 0.098, 1.532),  # 1
        (-10.282, d2, None),
        (5.229, 0.275, 1.641),
        (-5.229, d4, None),
        (3.291, 0.098, 1.623),  # 5
        (1.914, 1.065, None),
        (1.561, 0.116, 1.62),
        (-19.61, 0.01, None),
        (0.732, 0.222, 1.641),
        (4.563, 0.024, None),  # 10
        (-33.403, 0.392, 1.741),
        (0.491, 0.196, None),
        (2.564, 0.105, 1.757),
        (-1.479, d14, None),  # 14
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
out["f_lens_2"] = focal_length(build(table[2:4]))
out["f_rear"] = focal_length(build(table[6:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
