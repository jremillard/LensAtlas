"""Zoom lens of a copying machine, 185.5 to 210 mm, 0.5 to 2 times, 4 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d5, d7, d9
    1: (4.91, 13.62, 3.15, 15.05, 230.31),
    2: (4.07, 8.37, 6.3, 5.15, 312.2),
    3: (3.8, 6.7, 7.3, 2.0, 389.13),
    4: (3.8, 7.16, 6.84, 6.56, 453.84),
    5: (3.1, 8.61, 6.51, 21.14, 502.38),
}


def rows(d2, d4, d5, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (44.77, 10.0, 1.717),  # 1
        (141.86, d2, None),
        (-257.04, 2.4, 1.6398),
        (41.83, d4, None),
        (0.0, d5, None),  # 5
        (101.59, 6.3, 1.6968),
        (-108.62, d7, None),
        (250.0, 3.5, 1.5168),
        (84.03, d9, None),  # 9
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
