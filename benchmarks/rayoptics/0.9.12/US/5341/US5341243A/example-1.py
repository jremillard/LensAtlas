"""Zoom lens, 12 elements, 1 to 7.6 mm, f/1.65 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d25
    1: (0.26, 2.67, 0.82, 1.257968),
    2: (2.21, 0.72, 0.42, 1.660877),
    3: (2.77, 0.17, 1.0, 1.063203),
}


def rows(d5, d10, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (7.869, 0.138, 1.80518),  # 1
        (3.741, 0.759, 1.51633),
        (-12.767, 0.037, None),
        (3.112, 0.463, 1.60311),
        (11.504, d5, None),  # 5
        (9.688, 0.111, 1.6968),
        (1.091, 0.412, None),
        (-1.482, 0.111, 1.6968),
        (1.567, 0.333, 1.84666),
        (-13.469, d10, None),  # 10
        (0.0, 0.208, None),
        (27.33, 0.463, 1.63854),
        (-2.14, 0.084, None),
        (-1.586, 0.111, 1.80518),
        (-2.89, 0.027, None),  # 15
        (2.389, 0.24, 1.51633),
        (8.012, d17, None),
        (5.617, 0.111, 1.84666),
        (2.449, 0.148, None),
        (14.25, 0.407, 1.60311),  # 20
        (-2.69, 0.027, None),
        (2.808, 0.37, 1.51633),
        (-11.298, 0.74, None),
        (0.0, 0.74, 1.51633),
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
