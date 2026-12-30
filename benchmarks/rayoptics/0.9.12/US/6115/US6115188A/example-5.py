"""Telephoto lens, 14 elements, 294.6 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (160.901, 17.5, 1.48749),  # 1
    (-236.537, 1.47, None),
    (109.787, 13.0, 1.43875),
    (-36510.67, 4.1, None),
    (-252.975, 4.5, 1.804),  # 5
    (160.446, 29.63, None),
    (91.963, 17.0, 1.43875),
    (-303.068, 2.44, None),
    (49.41, 5.5, 1.5168),
    (41.061, 34.0, None),  # 10
    (258.07, 4.34, 1.846659),
    (-148.644, 0.24, None),
    (-143.583, 2.2, 1.882997),
    (73.831, 22.64, None),
    (0.0, 6.89, None),  # 15
    (86.175, 1.8, 1.846658),
    (37.454, 8.7, 1.740999),
    (-251.183, 1.0, None),
    (72.319, 5.0, 1.846658),
    (-265.5, 1.7, 1.6779),  # 20
    (32.565, 5.09, None),
    (-79.925, 1.65, 1.834807),
    (81.766, 2.0, None),
    (95.485, 4.7, 1.58913),
    (-358.724, 2.5, None),  # 25
    (64.449, 6.0, 1.62041),
    (-323.156, 10.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 58.493794, None),  # 29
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
