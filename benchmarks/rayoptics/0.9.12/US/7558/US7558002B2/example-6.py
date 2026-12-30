"""Zoom projection lens, 24 elements, focal length 1 to 1.33, f/1.63 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d15, d22, d26
    1: (0.623, 0.377, 1.047, 0.009, 0.033, 0.0004176984),
    2: (0.291, 0.319, 0.568, 0.802, 0.107, 0.00166995),
}


def rows(d6, d10, d13, d15, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (2.703, 0.31, 1.7859),  # 1
        (10.494, 0.01, 1.0),
        (2.088, 0.086, 1.713),
        (0.916, 0.519, 1.0),
        (-2.439, 0.066, 1.80518),  # 5
        (1.991, d6, 1.0),
        (-6.118, 0.374, 1.834),
        (-1.874, 0.012, 1.0),
        (2.74, 0.179, 1.84666),
        (8.981, d10, 1.0),  # 10
        (-2.745, 0.059, 1.56883),
        (1.756, 0.262, 1.6968),
        (-2.51, d13, 1.0),
        (46.375, 0.131, 1.62041),
        (-2.641, d15, 1.0),  # 15
        (1.574, 0.046, 1.62004),
        (1.076, 0.24, 1.0),
        (-0.867, 0.056, 1.84666),
        (2.16, 0.351, 1.62041),
        (-1.28, 0.01, 1.0),  # 20
        (5.385, 0.374, 1.58913),
        (-1.605, d22, 1.0),
        (3.141, 0.245, 1.80518),
        (-12.409, 0.49, 1.0),
        (0.0, 1.357, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
print(json.dumps(out))
