"""Zoom lens, 15 elements, 75 to 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d26
    1: (4.8, 39.1, 3.9, 41.01826),
    2: (43.0, 3.3, 1.5, 40.02578),
}


def rows(d5, d10, d13, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (95.7, 5.6, 1.5176),  # 1
        (735.6, 0.1, None),
        (102.8, 1.7, 1.7545),
        (46.0, 7.1, 1.6031),
        (1546.0, d5, None),  # 5
        (124.3, 1.2, 1.72),
        (41.0, 5.7, None),
        (-44.9, 1.5, 1.6),
        (44.3, 3.2, 1.7847),
        (285.3, d10, None),  # 10
        (-128.0, 1.9, 1.6057),
        (88.5, 1.8, 1.744),
        (245.4, d13, None),
        (0.0, 2.8, 1.4875),
        (-66.9, 0.1, None),  # 15
        (113.7, 2.6, 1.4875),
        (-238.7, 0.1, None),
        (34.5, 7.0, 1.4875),
        (-65.6, 2.7, 1.7569),
        (-1115.0, 42.3, None),  # 20
        (163.2, 5.2, 1.5168),
        (-171.4, 3.9, None),
        (-22.5, 1.5, 1.7352),
        (531.5, 3.9, None),
        (118.0, 6.0, 1.62),  # 25
        (-42.1, d26, None),  # 26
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
