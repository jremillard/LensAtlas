"""Zoom lens, 25 elements, 11.088 to 87.125 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.55  # no value depends on it

POSITIONS = {  # d6, d8, d14, d22, d25, d44
    1: (5.64, 10.47, 0.93, 0.63, 54.94, 6.20804),
    2: (5.64, 10.47, 54.73, 0.56, 1.2, 5.621347),
}


def rows(d6, d8, d14, d22, d25, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (108.18, 2.2, 1.6968),  # 1
        (40.0, 18.35, None),
        (-134.4, 2.2, 1.64),
        (104.56, 0.2, None),
        (63.59, 6.52, 1.7552),  # 5
        (118.37, d6, None),
        (-255.4, 7.41, 1.64),
        (-71.81, d8, None),
        (90.87, 2.0, 1.84666),
        (44.33, 0.25, None),  # 10
        (45.3, 10.7, 1.64),
        (15578.94, 0.2, None),
        (61.73, 8.23, 1.64),
        (-369.63, d14, None),
        (49.11, 1.0, 1.7725),  # 15
        (18.1, 6.73, None),
        (-96.0, 5.0, 1.51118),
        (-15.39, 0.8, 1.7725),
        (107.35, 3.3, None),
        (-18.39, 0.8, 1.6968),  # 20
        (171.64, 2.74, 1.92286),
        (-42.33, d22, None),
        (-205.29, 5.8, 1.56873),
        (-20.12, 1.3, 1.80518),
        (-26.75, d25, None),  # 25
        (0.0, 1.2, None),
        (39.93, 8.64, 1.6398),
        (-46.85, 1.4, 1.7725),
        (47.16, 5.3, None),
        (309.5, 6.54, 1.48749),  # 30
        (-38.22, 1.4, 1.8061),
        (-79.47, 0.29, None),
        (432.87, 4.43, 1.51633),
        (-89.34, 18.4, None),
        (92.9, 8.8, 1.48749),  # 35
        (-31.68, 1.5, 1.8061),
        (79.14, 0.3, None),
        (57.15, 8.69, 1.51633),
        (-46.05, 0.2, None),
        (56.22, 1.4, 1.7725),  # 40
        (26.29, 10.76, 1.51633),
        (-87.86, 6.0, None),
        (0.0, 72.6, 1.51633),
        (0.0, d44, None),  # 44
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
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:8]))
out["f_c"] = focal_length(build(table[8:14]))
print(json.dumps(out))
