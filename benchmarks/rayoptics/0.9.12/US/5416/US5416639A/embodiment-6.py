"""Zoom lens, 17 elements, 40.2 to 59.8 mm, f/2.2 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15, d23, d30
    1: (17.698, 2.031, 7.034, 39.703089),
    2: (8.738, 10.66, 5.254, 41.557635),
    3: (2.261, 17.707, 2.087, 45.005894),
}


def rows(d9, d15, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (4687.3004, 1.0659, 1.834),  # 1
        (45.8358, 3.8079, None),
        (229.7202, 1.6132, 1.59551),
        (83.4386, 0.5371, None),
        (52.4821, 4.6611, 1.84666),  # 5
        (501.6307, 2.9855, None),
        (-74.9661, 1.1233, 1.53113),
        (145.107, 1.3367, 1.74),
        (165.9146, d9, None),
        (141.5455, 5.1678, 1.8061),  # 10
        (-73.496, 0.6914, None),
        (65.2771, 1.5768, 1.834),
        (43.8078, 9.1667, 1.6968),
        (-43.8874, 1.72, 1.84666),
        (-615.6574, d15, None),  # 15
        (0.0, 4.1118, None),
        (93.4452, 2.4287, 1.80518),
        (47.9971, 1.4966, None),
        (30.8331, 3.4154, 1.53172),
        (99.3872, 2.4598, None),  # 20
        (-39.9044, 1.4714, 1.60311),
        (23.8495, 3.3323, 1.84666),
        (54.76, d23, None),
        (-3276.4132, 1.3122, 1.80518),
        (54.6188, 0.5381, None),  # 25
        (96.7077, 1.2188, 1.84666),
        (44.4318, 6.933, 1.6228),
        (-30.754, 0.063, None),
        (69.34, 5.9497, 1.8061),
        (-2091.2177, d30, None),  # 30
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
