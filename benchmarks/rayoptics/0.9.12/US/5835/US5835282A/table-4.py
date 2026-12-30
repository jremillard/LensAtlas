"""Zoom lens, 18 elements, 76.5 to 147 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d26, d29, d32
    1: (8.89, 38.26, 17.51, 4.46, 41.22464),
    2: (23.84, 25.71, 15.86, 6.1, 38.77632),
    3: (32.44, 3.5, 2.65, 19.32, 52.37044),
}


def rows(d8, d14, d26, d29, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (114.13, 7.0, 1.64006),  # 1
        (545.96, 0.2, None),
        (116.07, 8.1, 1.49782),
        (-5277.4, 0.2, None),
        (905.78, 3.0, 1.69895),  # 5
        (101.79, 0.2, None),
        (78.2, 7.2, 1.49782),
        (1017.9, d8, None),
        (-423.27, 1.4, 1.64006),
        (54.04, 3.3, 1.86074),  # 10
        (71.6, 6.2, None),
        (-81.94, 1.4, 1.74809),
        (54.45, 3.4, 1.80518),
        (171.39, d14, None),
        (0.0, 0.5, None),  # 15
        (494.18, 6.0, 1.603),
        (-54.94, 2.0, 1.80518),
        (-79.48, 0.2, None),
        (86.49, 4.2, 1.74809),
        (-989.48, 0.2, None),  # 20
        (49.69, 5.5, 1.74809),
        (132.19, 1.5, None),
        (511.65, 1.5, 1.80518),
        (51.74, 2.62, None),
        (94.7, 3.18, 1.8041),  # 25
        (457.92, d26, None),
        (-456.79, 1.5, 1.6172),
        (28.98, 3.6, 1.80518),
        (38.49, d29, None),
        (105.54, 6.8, 1.74809),  # 30
        (-50.0, 1.5, 1.69911),
        (-123.06, d32, None),  # 32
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
