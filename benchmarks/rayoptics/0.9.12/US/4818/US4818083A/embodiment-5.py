"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d23, d27
    1: (1.0, 35.159, 22.509, 3.578, 6.784214),
    2: (20.703, 15.456, 19.488, 6.598, 6.784359),
    3: (35.159, 1.0, 23.086, 3.0, 6.785436),
}


def rows(d6, d11, d18, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (238.5683, 1.5, 1.80518),  # 1
        (59.6039, 0.13, None),
        (61.5281, 7.1, 1.60311),
        (-150.6907, 0.15, None),
        (42.229, 4.7, 1.72),  # 5
        (119.9301, d6, None),
        (49.8486, 1.0, 1.834),
        (16.3739, 6.9, None),
        (-21.0451, 1.0, 1.6779),
        (24.8249, 3.9, 1.84666),  # 10
        (-148.0327, d11, None),
        (199.9856, 2.4, 1.80518),
        (-84.5931, 1.0, None),
        (0.0, 3.0, None),
        (50.2773, 3.7, 1.7725),  # 15
        (-107.1752, 1.2, None),
        (-42.6456, 1.2, 1.84666),
        (129.7076, d18, None),
        (352.8759, 4.2, 1.7725),
        (-41.6555, 0.15, None),  # 20
        (33.3832, 7.8, 1.6968),
        (-29.801, 1.2, 1.84666),
        (540.8846, d23, None),
        (0.0, 14.0, 1.51633),
        (0.0, 1.0, None),  # 25
        (0.0, 6.0, 1.51633),
        (0.0, d27, None),  # 27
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
