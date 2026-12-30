"""Zoom lens, 11 elements, 71.4 to 204.7 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (2.61, 33.03, 16.24, 55.294955),
    2: (43.79, 0.7, 7.6, 54.323829),
}


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (85.928, 5.87, 1.51633),  # 1
        (3163.754, 0.15, None),
        (74.621, 2.7, 1.80518),
        (46.745, 9.5, 1.51633),
        (270.121, d5, None),  # 5
        (-478.136, 1.2, 1.60311),
        (36.785, 4.76, None),
        (-44.609, 1.5, 1.6968),
        (41.313, 4.5, 1.80518),
        (-751.821, d10, None),  # 10
        (92.526, 6.47, 1.48749),
        (-29.544, 1.7, 1.80518),
        (-48.631, d13, None),
        (31.661, 4.85, 1.48749),
        (90.635, 33.59, None),  # 15
        (76.086, 3.88, 1.5231),
        (-150.885, 3.1, None),
        (-25.971, 1.9, 1.54072),
        (-93.715, d19, None),  # 19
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
print(json.dumps(out))
