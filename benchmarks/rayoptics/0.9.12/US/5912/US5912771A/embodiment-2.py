"""Zoom lens, 9 elements, 4.61 to 13.2 mm, f/2.2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d8, d18, d20
    1: (1.62, 11.99, 1.83, -0.0045518),
    2: (6.03, 5.81, 3.6, -0.007808612),
    3: (7.66, 1.16, 6.62, -0.01078309),
}


def rows(d2, d8, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (18.895, 3.36, 1.48749),  # 1
        (-8144.253, d2, None),
        (14.322, 1.0, 1.804),
        (4.263, 2.41, None),
        (-11.917, 0.9, 1.7725),  # 5
        (60.106, 0.1, None),
        (10.454, 1.85, 1.84666),
        (43.237, d8, None),
        (0.0, 0.84, None),
        (23.595, 1.64, 1.804),  # 10
        (-17.139, 0.1, None),
        (6.845, 2.38, 1.58913),
        (-12.857, 1.0, 1.84666),
        (16.348, 2.38, None),
        (7.081, 1.0, 1.80518),  # 15
        (4.112, 1.33, None),
        (6.926, 1.97, 1.71736),
        (5026.014, d18, None),
        (0.0, 3.3, 1.51823),
        (0.0, d20, None),  # 20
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
