"""Zoom lens, 16 elements, 12 to 234 mm, f/1.6 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.6  # no value depends on it

POSITIONS = {  # d5, d12, d15, d33
    1: (2.0, 62.32, 42.89, 0.0),
    2: (62.15, 4.84, 40.23, 0.0),
    3: (83.22, 21.55, 2.44, 0.0),
}


def rows(d5, d12, d15, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (151.327, 2.8, 1.7847),  # 1
        (86.0, 14.4, 1.618),
        (-704.0, 0.2, None),
        (93.5, 8.0, 1.497),
        (249.207, d5, None),  # 5
        (275.0, 1.9, 1.618),
        (50.165, 4.8, None),
        (-5402.519, 6.2, 1.84666),
        (-86.0, 1.9, 1.762),
        (-160.0, 1.9, None),  # 10
        (-64.907, 1.6, 1.72916),
        (96.2, d12, None),
        (-69.12, 1.6, 1.61772),
        (17.38, 2.9, 1.80518),
        (35.2, d15, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, 3.0, None),
        (121.5, 3.5, 1.804),
        (-121.5, 0.1, None),  # 20
        (98.849, 3.5, 1.6968),
        (-2100.0, 0.1, None),
        (54.344, 7.0, 1.48749),
        (-54.344, 1.4, 1.80518),
        (167.164, 0.1, None),  # 25
        (26.041, 4.7, 1.497),
        (57.091, 13.2, None),
        (21.5, 2.4, 1.7495),
        (13.9, 10.4, None),
        (27.682, 3.7, 1.51633),  # 30
        (-84.0, 17.13, None),
        (0.0, 3.5, 1.51633),
        (0.0, d33, None),  # 33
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
