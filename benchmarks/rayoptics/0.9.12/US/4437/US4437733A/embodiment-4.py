"""Zoom lens, 14 elements, 10.5 to 105 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (0.96, 50.07, 5.12, 13.45),
    2: (30.8, 15.74, 9.61, 13.45),
    3: (46.55, 4.48, 5.12, 13.45),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (97.177, 1.3, 1.80518),  # 1
        (53.212, 12.5, 1.6516),
        (-799.589, 0.1, None),
        (55.667, 7.0, 1.5186),
        (172.998, d5, None),  # 5
        (167.781, 1.0, 1.6516),
        (16.132, 6.1, None),
        (-23.692, 1.0, 1.58913),
        (18.905, 4.0, 1.72825),
        (330.951, d10, None),  # 10
        (-24.955, 1.0, 1.60311),
        (-349.908, d12, None),
        (-211.0, 3.4, 1.74443),
        (-30.53, 0.1, None),
        (66.041, 6.8, 1.58913),  # 15
        (-24.732, 1.1, 1.7847),
        (-83.595, 0.1, None),
        (40.841, 2.6, 1.713),
        (167.23, 30.0, None),
        (48.248, 1.0, 1.7495),  # 20
        (10.845, 5.0, 1.56883),
        (-115.462, 1.0, None),
        (60.0, 2.1, 1.79631),
        (-336.344, d24, None),  # 24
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
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:10]))
out["fg3"] = focal_length(build(table[10:12]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
