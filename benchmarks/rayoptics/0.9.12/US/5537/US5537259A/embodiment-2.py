"""Zoom lens, 18 elements, 72.1 to 193.9 mm, f/2.924. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d17, d22, d35
    1: (8.62, 1.5, 36.7, 12.22, 53.38037),
    2: (26.51, 12.82, 18.29, 1.42, 53.38748),
    3: (33.11, 17.0, 1.03, 7.9, 53.39397),
}


def rows(d6, d10, d17, d22, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (225.542, 2.5, 1.7495),  # 1
        (104.642, 0.28, None),
        (108.61, 9.27, 1.497),
        (-265.354, 0.1, None),
        (75.092, 4.7, 1.497),  # 5
        (140.045, d6, None),
        (59.544, 1.6, 1.84666),
        (49.09, 0.99, None),
        (54.762, 7.79, 1.52542),
        (1743.971, d10, None),  # 10
        (-530.206, 1.4, 1.83481),
        (37.558, 5.68, None),
        (-79.17, 1.4, 1.48749),
        (40.477, 5.04, 1.84666),
        (2687.975, 2.31, None),  # 15
        (-69.555, 1.4, 1.713),
        (-2323.188, d17, None),
        (221.017, 3.19, 1.60311),
        (-138.222, 0.15, None),
        (1868.115, 5.61, 1.497),  # 20
        (-44.515, 1.4, 1.834),
        (-84.287, d22, None),
        (50.371, 3.37, 1.788),
        (96.72, 3.4, None),
        (0.0, 7.83, None),  # 25
        (35.719, 6.29, 1.497),
        (364.987, 0.18, None),
        (426.065, 4.23, 1.64769),
        (30.169, 18.38, None),
        (564.115, 3.7, 1.62374),  # 30
        (-75.863, 14.24, None),
        (-41.096, 1.8, 1.834),
        (-79.119, 0.15, None),
        (88.271, 3.22, 1.83481),
        (631.452, d35, None),  # 35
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
