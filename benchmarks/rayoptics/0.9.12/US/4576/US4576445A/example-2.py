"""Zoom lens, 17 elements, 36 to 101.999 mm, f/3.34 to 4.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d29
    1: (0.346, 15.249, 7.529, 47.560631),
    2: (9.59, 8.507, 5.026, 56.805879),
    3: (17.901, 3.822, 1.401, 65.114475),
}


def rows(d5, d12, d15, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (96.162, 1.1, 1.86074),  # 1
        (48.6, 5.8, 1.6228),
        (791.454, 0.2, None),
        (38.5, 5.2, 1.62041),
        (201.163, d5, None),  # 5
        (145.0, 0.9, 1.84042),
        (17.132, 4.3, None),
        (-293.874, 3.2, 1.80518),
        (-24.2, 0.9, 1.78797),
        (93.157, 1.3, None),  # 10
        (26.0, 1.7, 1.80518),
        (34.047, d12, None),
        (-19.458, 1.0, 1.6968),
        (29.43, 3.8, 1.79631),
        (-45.453, d15, None),  # 15
        (82.943, 3.0, 1.62041),
        (-70.737, 0.2, None),
        (69.486, 5.5, 1.62299),
        (-23.703, 0.9, 1.79504),
        (-77.225, 0.2, None),  # 20
        (36.035, 5.2, 1.62041),
        (-466.547, 6.4, None),
        (-159.0, 4.0, 1.87739),
        (26.496, 2.4, None),
        (156.352, 2.5, 1.5168),  # 25
        (-42.344, 0.2, None),
        (40.144, 5.9, 1.54814),
        (-20.693, 1.0, 1.79668),
        (-181.842, d29, None),  # 29
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
