"""Zoom lens, 12 elements, 103 to 295.18 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d17, d22
    1: (5.09, 30.32, 4.0, 27.36, 44.620164),
    2: (28.86, 19.63, 13.17, 19.28, 53.749789),
    3: (53.59, 9.34, 21.87, 2.46, 71.61764),
}


def rows(d5, d9, d14, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (143.702, 2.7, 1.80518),  # 1
        (82.618, 7.2, 1.48749),
        (-195.67, 0.2, None),
        (59.892, 4.4, 1.48749),
        (134.744, d5, None),  # 5
        (-99.755, 1.3, 1.83481),
        (28.536, 2.42, None),
        (34.301, 3.6, 1.78472),
        (415.447, d9, None),
        (0.0, 6.5, None),  # 10
        (-206.016, 1.6, 1.84666),
        (134.483, 2.6, None),
        (142.033, 5.3, 1.6172),
        (-38.583, d14, None),
        (39.05, 6.5, 1.48749),  # 15
        (-38.92, 1.4, 1.834),
        (-101.882, d17, None),
        (596.864, 1.1, 1.83481),
        (39.37, 1.15, None),
        (-207.111, 2.7, 1.78472),  # 20
        (-21.199, 1.1, 1.883),
        (-812.0, d22, None),  # 22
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
