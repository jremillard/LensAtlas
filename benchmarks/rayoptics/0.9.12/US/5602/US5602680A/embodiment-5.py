"""Zoom projection lens, 11 elements, 90 to 34.8 mm, f/11 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d20, d22
    1: (1.0, 32.9, 0.5904167),
    2: (12.02, 12.54, 0.5050192),
    3: (31.8, 0.41, 0.5952563),
}


def rows(d4, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-44.25, 1.2, 1.6968),  # 1
        (53.82, 1.6, 1.8074),
        (406.72, 0.45, None),
        (0.0, d4, None),
        (70.06, 4.0, 1.5014),  # 5
        (-107.58, 0.3, None),
        (42.72, 3.3, 1.4866),
        (138.65, 0.1, None),
        (20.82, 7.5, 1.4861),
        (-209.39, 0.2, None),  # 10
        (19.18, 6.3, 1.4861),
        (-67.16, 3.32, 1.9225),
        (13.78, 2.73, None),
        (35.07, 7.0, 1.6165),
        (-13.24, 2.0, 1.9326),  # 15
        (-49.63, 6.5, None),
        (-17.31, 2.0, 1.755),
        (334.81, 1.65, None),
        (84.15, 6.0, 1.6734),
        (-41.77, d20, None),  # 20
        (0.0, 3.0, 1.5168),
        (0.0, d22, None),  # 22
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
