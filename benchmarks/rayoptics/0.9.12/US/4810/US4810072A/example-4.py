"""Zoom lens, 11 elements, 29 to 67.8 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d19, d22
    1: (29.389, 0.202, 1.8, 36.588104),
    2: (9.38, 6.186, 10.1, 36.599208),
    3: (0.821, 12.17, 18.4, 36.617111),
}


def rows(d6, d18, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (52.1, 1.8, 1.79952),  # 1
        (18.5, 7.0, None),
        (11191.64, 1.45, 1.7725),
        (51.76, 2.2, None),
        (30.63, 3.2, 1.80518),  # 5
        (80.73, d6, None),
        (28.04, 3.4, 1.6516),
        (989.54, 1.55, None),
        (0.0, 0.45, None),
        (29.67, 2.8, 1.60311),  # 10
        (47.51, 0.12, None),
        (17.76, 2.8, 1.60311),
        (44.09, 1.62, None),
        (-891.52, 1.3, 1.84666),
        (23.0, 1.48, 1.834),  # 15
        (15.0, 2.16, None),
        (70.04, 2.6, 1.72342),
        (-39.48, d18, None),
        (0.0, d19, None),
        (-61.96, 1.2, 1.7859),  # 20
        (1065.77, 4.0, 1.54814),
        (-46.61, d22, None),  # 22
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
