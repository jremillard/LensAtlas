"""Projection zoom lens, 5 elements, 22.19 to 24.41 mm, f/2.4 to 2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d10, d13
    1: (33.44, 23.29, -0.005560376),
    2: (28.51, 24.71, -0.006259259),
    3: (34.22, 23.29, -0.005699962),
    4: (29.29, 24.71, -0.00642815),
}


def rows(d2, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (131.1194, 1.5, 1.67003),  # 1
        (23.6836, d2, None),
        (153.5265, 3.66, 1.7725),
        (-44.9831, 0.2, None),
        (17.2971, 6.29, 1.67003),  # 5
        (30.1714, 5.16, None),
        (-33.5518, 5.36, 1.78472),
        (17.1668, 0.44, None),
        (28.3402, 4.71, 1.7725),
        (-21.63, d10, None),  # 10
        (0.0, 1.05, 1.5168),
        (0.0, 0.7, None),
        (0.0, d13, None),  # 13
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
