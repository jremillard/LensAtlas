"""Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17, d26
    1: (14.386, 3.568, 4.025, 12.562, 19.42334),
    2: (7.514, 10.944, 7.698, 8.385, 19.36711),
    3: (2.4, 14.633, 14.35, 3.158, 19.43483),
}


def rows(d6, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (121.726, 5.6, 1.7552),  # 1
        (-260.432, 0.2, None),
        (84.578, 2.8, 1.48749),
        (24.744, 9.0, None),
        (-42.886, 2.0, 1.65844),  # 5
        (-378.53, d6, None),
        (68.04, 7.5, 1.717),
        (-28.581, 2.0, 1.84666),
        (-74.342, 0.2, None),
        (111.679, 3.4, 1.7859),  # 10
        (-1320.455, 6.8, None),
        (0.0, d12, None),
        (-1171.433, 5.3, 1.84666),
        (-30.248, 2.0, 1.60342),
        (169.168, d15, None),  # 15
        (-35.84, 2.0, 1.58144),
        (171.552, d17, None),
        (-95.333, 2.0, 1.84666),
        (54.919, 11.5, 1.48749),
        (-43.377, 0.2, None),  # 20
        (124.687, 8.6, 1.62041),
        (-111.31, 0.2, None),
        (75.914, 9.3, 1.72342),
        (-380.591, 0.0, None),
        (0.0, 44.0, 1.5168),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
