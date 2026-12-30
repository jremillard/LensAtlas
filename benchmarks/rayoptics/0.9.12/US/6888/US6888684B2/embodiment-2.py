"""Zoom lens, 25 elements, 9.85 to 398.91 mm, f/2.07 to 3.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 24
EPD = 0.49  # no value depends on it

POSITIONS = {  # d10, d18, d23, d48
    1: (1.0, 132.845, 5.234, 17.882797),
    2: (132.977, 4.729, 1.374, 17.872463),
}


def rows(d10, d18, d23, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (472.498, 3.0, 1.80922),  # 1
        (142.575, 1.435, None),
        (143.361, 14.243, 1.43497),
        (-961.275, 11.207, None),
        (175.877, 7.531, 1.43986),  # 5
        (668.331, 0.12, None),
        (166.361, 7.347, 1.43986),
        (581.315, 0.12, None),
        (150.409, 8.325, 1.49846),
        (711.179, d10, None),  # 10
        (190.613, 1.2, 1.88814),
        (20.778, 7.535, None),
        (-57.027, 5.274, 1.81643),
        (-21.511, 1.0, 1.8081),
        (124.189, 0.12, None),  # 15
        (43.994, 5.205, 1.72793),
        (-92.042, 1.0, 1.88814),
        (-921.338, d18, None),
        (-156.952, 3.83, 1.85495),
        (-34.916, 1.2, 1.8081),  # 20
        (777.843, 3.3, None),
        (-37.053, 1.252, 1.73234),
        (-205.273, d23, None),
        (0.0, 2.194, None),
        (-289.202, 4.76, 1.58428),  # 25
        (-49.832, 0.125, None),
        (127.993, 8.104, 1.43497),
        (-72.788, 0.59, None),
        (153.657, 4.081, 1.74262),
        (-145.623, 1.976, None),  # 30
        (101.474, 6.026, 1.49846),
        (-63.299, 1.311, 1.81265),
        (-282.932, 4.921, None),
        (-88.953, 1.2, 1.88814),
        (226.005, 42.504, None),  # 35
        (79.132, 5.307, 1.77463),
        (-103.785, 0.87, None),
        (48.817, 6.197, 1.80754),
        (-87.275, 1.203, 1.85509),
        (22.092, 1.043, None),  # 40
        (22.495, 10.748, 1.45151),
        (-24.88, 1.737, 1.8702),
        (86.869, 1.141, None),
        (67.175, 7.14, 1.45167),
        (-28.049, 0.0, None),  # 45
        (0.0, 33.0, 1.6117),
        (0.0, 13.2, 1.51825),
        (0.0, d48, None),  # 48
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
