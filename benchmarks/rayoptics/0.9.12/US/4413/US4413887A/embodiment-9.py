"""Zoom lens, 8 elements, 28.09 to 47.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16
    1: (23.4, 37.69034),
    2: (0.37, 51.91958),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (134.898, 3.89, 1.49831),  # 1
        (-233.499, 0.1, None),
        (377.021, 1.25, 1.6968),
        (19.288, 8.76, None),
        (-97.151, 1.64, 1.6968),  # 5
        (53.184, 1.54, None),
        (37.855, 5.05, 1.8061),
        (-366.117, d8, None),
        (41.265, 5.98, 1.62041),
        (-76.125, 0.1, None),  # 10
        (20.625, 2.87, 1.62041),
        (53.136, 4.31, None),
        (-67.244, 6.85, 1.7847),
        (19.866, 1.28, None),
        (67.611, 3.35, 1.72342),  # 15
        (-30.241, d16, None),  # 16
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
out["f_F"] = focal_length(build(table[0:8]))
out["f_R"] = focal_length(build(table[8:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
