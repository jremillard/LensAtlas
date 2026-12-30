"""Zoom lens, 20 elements, 8.215 to 47.356 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d11, d14, d37
    1: (1.197, 27.216, 2.097, 10.16966),
    2: (20.213, 4.851, 5.446, 10.16945),
    3: (24.642, 1.521, 4.348, 10.16878),
}


def rows(d6, d11, d14, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (73.78, 1.6, 1.92286),  # 1
        (43.9, 2.4, None),
        (46.98, 9.4, 1.618),
        (-284.27, 0.15, None),
        (35.46, 7.0, 1.618),  # 5
        (153.35, d6, None),
        (360.3, 0.65, 1.883),
        (13.2, 3.57, None),
        (-24.56, 0.7, 1.7865),
        (14.64, 2.65, 1.92286),  # 10
        (304.23, d11, None),
        (-25.83, 0.65, 1.8061),
        (20.2, 2.0, 1.80518),
        (0.0, d14, None),
        (-70.31, 1.6, 1.62041),  # 15
        (-24.77, 0.12, None),
        (164.92, 2.1, 1.62041),
        (-30.79, 0.66, None),
        (-18.77, 0.65, 1.80518),
        (-24.0, 0.12, None),  # 20
        (39.44, 2.15, 1.62041),
        (-83.36, 0.61, None),
        (-32.68, 0.65, 1.80518),
        (-51.95, 16.54, None),
        (69.36, 0.65, 1.80518),  # 25
        (33.92, 0.13, None),
        (214.9, 1.85, 1.713),
        (-42.85, 0.15, None),
        (41.82, 0.65, 1.80518),
        (25.93, 0.29, None),  # 30
        (34.51, 2.1, 1.713),
        (-106.93, 0.15, None),
        (142.16, 0.65, 1.80518),
        (47.62, 2.1, 1.713),
        (-102.98, 3.2, None),  # 35
        (0.0, 16.0, 1.51633),
        (0.0, d37, None),  # 37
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
out["f_a"] = focal_length(build(table[6:11]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
