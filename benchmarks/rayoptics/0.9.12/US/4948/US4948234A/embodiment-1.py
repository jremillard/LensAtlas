"""Zoom lens, 13 elements, 9 to 27 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d6, d9, d25
    1: (0.6, 8.079, 8.211, 0.2331736),
    2: (6.932, 3.0, 6.958, 0.2331499),
    3: (12.09, 3.5, 1.3, 0.2331747),
}


def rows(d4, d6, d9, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (20.3488, 1.5, 1.84666),  # 1
        (15.2153, 0.6, None),
        (16.5, 6.0, 1.6968),
        (0.0, d4, None),
        (83.9854, 0.9, 1.6968),  # 5
        (8.8284, d6, None),
        (-16.1232, 0.9, 1.6968),
        (10.1226, 2.0, 1.84666),
        (0.0, d9, None),
        (0.0, 1.5, None),  # 10
        (11.0781, 3.9103, 1.762),
        (-18.7014, 0.21, None),
        (-11.4039, 1.0, 1.84666),
        (11.4039, 1.8261, None),
        (29.9355, 3.2, 1.7725),  # 15
        (-12.0531, 0.15, None),
        (46.8792, 2.2, 1.6968),
        (-60.6872, 4.95, None),
        (0.0, 9.1, 1.51633),
        (0.0, 5.1, 1.54771),  # 20
        (0.0, 0.9, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),
        (0.0, 0.6, 1.48749),
        (0.0, d25, None),  # 25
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
