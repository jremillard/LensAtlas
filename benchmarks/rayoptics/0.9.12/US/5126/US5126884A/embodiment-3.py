"""Zoom lens, 11 elements, 28.8018 to 48.5048 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (8.7904, 7.4019),
    2: (6.4676, 13.5812),
    3: (3.4642, 27.037),
}


def rows(d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (28.78, 1.0, 1.7481),  # 1
        (11.27, 2.6, None),
        (13.256, 5.0, 1.54739),
        (-140.173, 2.1, None),
        (-17.493, 3.4, 1.67025),  # 5
        (-25.499, 1.0, None),
        (-143.198, 0.9, 1.77279),
        (10.344, 5.6, 1.56384),
        (-40.288, 0.1, None),
        (26.584, 4.3, 1.48749),  # 10
        (-10.323, 1.5, 1.86994),
        (-14.227, 0.55, None),
        (-120.0, 1.5, 1.49782),
        (-36.074, d14, None),
        (-31.85, 3.1, 1.6968),  # 15
        (-14.8, 1.9, None),
        (-13.005, 1.3, 1.62041),
        (-64.157, 4.5, None),
        (-13.605, 1.3, 1.62041),
        (-100.951, d20, None),  # 20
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
out["f_g1"] = focal_length(build(table[0:14]))
out["f_g2"] = focal_length(build(table[14:20]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
