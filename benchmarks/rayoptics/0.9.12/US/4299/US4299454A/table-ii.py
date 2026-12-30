"""Zoom lens, 15 elements, 25.5 to 125 mm, f/3.3 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d14, d18, d27
    1: (1.2, 20.61, 6.71, 19.73, 38.95896),
    2: (7.76, 16.97, 0.5, 10.93, 50.98713),
    3: (25.12, 4.38, 4.88, 0.5, 52.09399),
    4: (29.66, 1.7, 0.5, 0.5, 54.86359),
}


def rows(d6, d13, d14, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (185.9987, 3.0, 1.847),  # 1
        (49.6058, 1.768, None),
        (51.2413, 11.7, 1.743),
        (-323.9418, 0.15, None),
        (37.4951, 6.0, 1.806),  # 5
        (70.1003, d6, None),
        (118.442, 2.0, 1.85),
        (13.2349, 6.735, None),
        (-49.699, 2.0, 1.835),
        (42.7192, 0.1, None),  # 10
        (24.7201, 7.641, 1.689),
        (-13.4465, 2.0, 1.713),
        (-223.5334, d13, None),
        (0.0, d14, None),
        (47.1016, 1.5, 1.847),  # 15
        (25.6722, 1.409, None),
        (31.459, 4.3, 1.762),
        (-100.8025, d18, None),
        (40.3475, 2.0, 1.847),
        (25.3014, 7.0, 1.589),  # 20
        (-95.347, 0.15, None),
        (59.529, 2.5, 1.835),
        (20.2397, 6.1, 1.488),
        (-564.7725, 7.154, None),
        (220.4092, 2.5, 1.85),  # 25
        (28.9627, 6.1, 1.488),
        (-83.7917, d27, None),  # 27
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
