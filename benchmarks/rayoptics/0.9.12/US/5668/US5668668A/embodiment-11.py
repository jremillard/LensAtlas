"""Zoom lens, 10 elements, 41 to 78 mm, f/4.1 to 6.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18, d20
    1: (29.8535, 10.00955, 6.99989, 40.035918),
    2: (16.02182, 14.11697, 16.72415, 40.036305),
    3: (3.99996, 10.05648, 32.8065, 40.037049),
}


def rows(d6, d11, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (56.1797, 1.7, 1.6516),  # 1
        (19.0753, 9.0, None),
        (-102.6072, 1.2, 1.6968),
        (-402.8601, 0.5, None),
        (23.8515, 3.6, 1.69895),  # 5
        (30.4342, d6, None),
        (26.5142, 4.0, 1.6228),
        (-45.0, 1.0, 1.67163),
        (3813.9157, 1.0, None),
        (18.6686, 1.0, 1.90265),  # 10
        (15.1761, d11, None),
        (0.0, 0.0, None),
        (15.9858, 4.0, 1.552),
        (138.2929, 1.5, None),
        (-153.5728, 6.0, 1.7495),  # 15
        (15.3828, 2.0, None),
        (27.3218, 4.5, 1.67003),
        (-89.4819, d18, None),
        (355.8035, 1.2526, 1.64),
        (124.5345, d20, None),  # 20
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
