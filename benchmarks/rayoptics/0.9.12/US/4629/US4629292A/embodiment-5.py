"""Zoom lens, 12 elements, 71.7 to 204 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (2.38, 33.118, 13.654, 58.318),
    2: (25.521, 21.431, 2.2, 58.318),
    3: (39.24, 1.718, 8.194, 58.318),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (154.293, 2.5, 1.76182),  # 1
        (65.116, 6.5, 1.58913),
        (-1522.571, 0.2, None),
        (80.244, 5.0, 1.58913),
        (-5708.864, d5, None),  # 5
        (-333.96, 3.6, 1.84666),
        (-39.227, 1.5, 1.713),
        (51.211, 3.8, None),
        (-44.78, 1.5, 1.6968),
        (282.575, d10, None),  # 10
        (118.323, 6.1, 1.56883),
        (-30.924, 1.5, 1.7552),
        (-58.869, d13, None),
        (34.097, 6.16, 1.56883),
        (337.322, 7.9, None),  # 15
        (-110.854, 2.05, 1.80518),
        (172.807, 17.46, None),
        (115.539, 5.14, 1.58144),
        (-51.306, 9.97, None),
        (-24.684, 2.05, 1.713),  # 20
        (-52.917, d21, None),  # 21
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
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[13:21]))
out["f_g3"] = focal_length(build(table[13:17]))
out["f_g4"] = focal_length(build(table[17:21]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
