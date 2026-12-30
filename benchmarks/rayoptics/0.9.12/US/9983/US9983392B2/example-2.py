"""Projection zoom lens, 18 elements, 59.92 to 36.7 mm, f/2.52 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d14, d16, d23, d35
    1: (12.63, 7.13, 1.0, 42.48, 3.2, 15.87),
    2: (12.63, 7.13, 16.79, 26.69, 10.32, 8.76),
    3: (12.63, 21.89, 14.96, 13.78, 18.07, 1.0),
}


def rows(d8, d10, d14, d16, d23, d35):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (60.86, 14.33, 1.713),  # 1
        (528.23, 0.22, None),
        (163.94, 5.79, 1.48749),
        (36.89, 13.62, None),
        (-510.39, 2.56, 1.54072),  # 5
        (103.44, 7.37, None),
        (-74.62, 2.51, 1.64769),
        (76.74, d8, None),
        (-82.4, 4.2, 1.7433),
        (-47.87, d10, None),  # 10
        (-47.15, 2.41, 1.54072),
        (-124.33, 0.2, None),
        (-637.74, 4.93, 1.618),
        (-66.34, d14, None),
        (62.02, 5.53, 1.618),  # 15
        (37744.75, d16, None),
        (-160.67, 1.76, 1.5168),
        (61.67, 5.24, None),
        (-64.18, 2.29, 1.5168),
        (81.83, 2.14, None),  # 20
        (89.01, 3.47, 1.80809),
        (-321.35, 1.57, None),
        (0.0, d23, None),
        (457.79, 8.35, 1.437),
        (-30.74, 2.25, None),  # 25
        (-28.93, 1.95, 1.8061),
        (-50.24, 1.0, None),
        (48.49, 6.89, 1.497),
        (-127.83, 14.67, None),
        (322.35, 4.34, 1.437),  # 30
        (-58.25, 4.97, None),
        (-43.03, 1.69, 1.60342),
        (36.66, 9.5, None),
        (56.23, 7.77, 1.437),
        (-65.81, d35, None),  # 35
        (69.95, 4.15, 1.7433),
        (0.0, 19.0, None),
        (0.0, 25.0, 1.5168),
        (0.0, 3.0, None),
        (0.0, 1.1, 1.48749),  # 40
        (0.0, 0.7, None),  # 41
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
