"""Zoom lens, 7 elements, 20.6 to 58.17 mm, f/4.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (9.417, 9.978, 5.69),
    2: (7.975, 4.345, 22.65),
    3: (6.079, 1.0, 50.54),
}


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (29.255, 1.0, 1.71616),  # 1
        (9.542, 3.277, None),
        (16.31, 3.205, 1.57835),
        (-2039.98, d4, None),
        (0.0, 2.413, None),  # 5
        (-31.115, 2.092, 1.48914),
        (-13.06, 0.2, None),
        (32.76, 4.766, 1.48914),
        (-7.99, 1.0, 1.76167),
        (-13.705, d10, None),  # 10
        (-17.25, 2.782, 1.81265),
        (-12.25, 2.182, None),
        (-11.26, 1.0, 1.71616),
        (64.01, d14, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg_1"] = focal_length(build(table[0:4]))
out["fg_2"] = focal_length(build(table[5:10]))
out["fg_3"] = focal_length(build(table[10:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
