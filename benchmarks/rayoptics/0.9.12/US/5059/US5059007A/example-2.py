"""Zoom lens, 16 elements, 82 to 195 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d17, d29
    1: (18.702, 26.043, 17.6, 39.71935),
    2: (45.804, 14.436, 2.104, 39.72271),
    3: (59.141, 0.832, 2.371, 39.72708),
}


def rows(d9, d14, d17, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (100.22, 3.0, 1.80518),  # 1
        (65.64, 0.1, None),
        (65.34, 11.8, 1.497),
        (-453.37, 0.15, None),
        (89.1, 6.8, 1.497),  # 5
        (1112.94, 2.033, None),
        (1303.27, 4.2, 1.80518),
        (-215.91, 2.8, 1.67003),
        (149.41, d9, None),
        (-180.26, 1.4, 1.804),  # 10
        (47.34, 5.25, None),
        (-54.09, 1.4, 1.60311),
        (51.31, 4.3, 1.84666),
        (-813.65, d14, None),
        (138.18, 7.3, 1.497),  # 15
        (-33.75, 1.4, 1.834),
        (-52.92, d17, None),
        (56.19, 5.43, 1.804),
        (335.01, 8.0, None),
        (48.12, 3.04, 1.7725),  # 20
        (80.63, 4.27, None),
        (-1129.31, 5.02, 1.80518),
        (41.68, 14.35, None),
        (160.36, 4.47, 1.6223),
        (-72.79, 21.53, None),  # 25
        (-41.18, 1.66, 1.7725),
        (-91.11, 3.0, None),
        (70.09, 3.8, 1.72),
        (387.33, d29, None),  # 29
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
