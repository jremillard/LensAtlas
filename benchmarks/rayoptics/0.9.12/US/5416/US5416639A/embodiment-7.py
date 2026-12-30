"""Zoom lens, 17 elements, 40.1 to 59.9 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15, d23, d30
    1: (16.965, 1.497, 6.706, 37.727249),
    2: (8.963, 10.8, 5.43, 37.628628),
    3: (2.491, 18.152, 2.192, 40.232704),
}


def rows(d9, d15, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (7066.1589, 1.1762, 1.834),  # 1
        (45.3679, 3.8512, None),
        (234.2121, 1.614, 1.59551),
        (81.1349, 0.4993, None),
        (53.0793, 4.6837, 1.84666),  # 5
        (563.0834, 2.4928, None),
        (-95.0232, 1.1991, 1.53113),
        (202.8226, 1.3991, 1.74),
        (134.4132, d9, None),
        (105.7047, 5.2659, 1.8061),  # 10
        (-82.9131, 0.7038, None),
        (57.6589, 1.5955, 1.834),
        (44.7414, 9.1937, 1.6968),
        (-48.9894, 1.8041, 1.84666),
        (-3333.4457, d15, None),  # 15
        (0.0, 4.1772, None),
        (101.5239, 2.5241, 1.80518),
        (45.9697, 1.6219, None),
        (34.552, 3.5052, 1.53172),
        (124.3129, 2.4994, None),  # 20
        (-38.4675, 1.5667, 1.60311),
        (23.5327, 3.4095, 1.84666),
        (61.0593, d23, None),
        (-504.2578, 1.3495, 1.80518),
        (53.4891, 0.6071, None),  # 25
        (97.8294, 1.2996, 1.84666),
        (41.4667, 7.0261, 1.6228),
        (-30.3024, 0.2564, None),
        (50.9312, 6.1001, 1.8061),
        (312.7578, d30, None),  # 30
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
