"""Zoom lens, 13 elements, 71.27 to 149.72 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d23
    1: (2.16, 25.58, 35.937477),
    2: (21.53, 14.39, 35.945134),
    3: (32.57, 1.0, 35.945204),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (109.98, 2.4, 1.80518),  # 1
        (61.22, 7.03, 1.60311),
        (-640.17, 0.15, None),
        (101.81, 3.5, 1.51633),
        (2429.94, d5, None),  # 5
        (-230.5, 1.5, 1.72),
        (42.73, 4.29, None),
        (-52.59, 1.5, 1.63854),
        (41.39, 3.3, 1.80518),
        (-990.2, d10, None),  # 10
        (103.62, 5.1, 1.50137),
        (-33.16, 1.5, 1.80518),
        (-55.14, 1.59, None),
        (31.44, 4.0, 1.49831),
        (150.8, 0.15, None),  # 15
        (35.76, 2.6, 1.49831),
        (76.09, 1.38, None),
        (302.74, 1.6, 1.80518),
        (78.4, 38.91, None),
        (-16.54, 1.6, 1.66672),  # 20
        (-36.96, 0.15, None),
        (81.47, 3.3, 1.59551),
        (-103.55, d23, None),  # 23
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
