"""Zoom lens, 10 elements, 72 to 195 mm, f/4.1 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d18
    1: (8.34, 24.61, 40.466859),
    2: (31.66, 11.26, 53.28027),
    3: (39.26, 3.0, 66.583803),
}


def rows(d4, d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (63.215, 2.5, 1.80518),  # 1
        (43.227, 2.04, None),
        (45.093, 9.35, 1.51633),
        (-196.091, d4, None),
        (-74.12, 1.5, 1.6968),  # 5
        (74.12, 2.3, None),
        (-77.372, 1.6, 1.6968),
        (28.668, 3.9, 1.80518),
        (152.463, d9, None),
        (74.25, 4.4, 1.51633),  # 10
        (-74.25, 0.1, None),
        (43.576, 5.51, 1.51633),
        (-43.576, 1.7, 1.80518),
        (-556.747, 27.06, None),
        (111.6, 4.54, 1.66892),  # 15
        (-111.6, 17.88, None),
        (-26.48, 1.7, 1.6779),
        (-75.773, d18, None),  # 18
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
