"""Zoom lens, 13 elements, 8.70759 to 24.81663 mm, f/1.006. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d25
    1: (1.791, 15.056, 10.134, 7.881753),
    2: (10.462, 9.92, 6.5, 7.881805),
    3: (15.599, 1.249, 10.134, 7.881929),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (103.693, 2.0, 1.8051),  # 1
        (36.803, 7.44, 1.5891),
        (-90.863, 0.12, None),
        (27.115, 4.4, 1.5891),
        (96.972, d5, None),  # 5
        (-921.159, 0.9, 1.6229),
        (11.497, 3.38, None),
        (-18.128, 0.9, 1.5163),
        (15.291, 2.63, 1.8051),
        (76.146, d10, None),  # 10
        (34.963, 2.56, 1.5891),
        (-69.154, d12, None),
        (0.0, 2.5, None),
        (31.099, 2.27, 1.6935),
        (405.807, 0.1, None),  # 15
        (23.775, 2.73, 1.7725),
        (-90.508, 1.01, None),
        (-18.182, 5.04, 1.8051),
        (16.803, 3.88, None),
        (67.616, 4.89, 1.6935),  # 20
        (-14.905, 0.1, None),
        (13.89, 4.9, 1.7725),
        (-30.63, 0.16, None),
        (-28.867, 0.8, 1.8051),
        (58.855, d25, None),  # 25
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
out["f_a"] = focal_length(build(table[0:5]))
out["f_b"] = focal_length(build(table[5:10]))
out["f_c"] = focal_length(build(table[10:12]))
out["f_d"] = focal_length(build(table[13:25]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
