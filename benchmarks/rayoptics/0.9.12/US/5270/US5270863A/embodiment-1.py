"""Zoom lens, 5 elements, 10 to 16 mm, f/4.5 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d8, d10, d12
    1: (7.825, 2.893, 4.166, 1.143571),
    2: (5.119, 4.508, 5.256, 1.143099),
    3: (2.043, 5.136, 7.734, 1.14247),
}


def rows(d2, d8, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-21.6988, 1.0, 1.72916),  # 1
        (24.6193, d2, None),
        (0.0, 0.2, None),
        (18.9362, 1.6, 1.79952),
        (-15.4573, 0.2, None),  # 5
        (6.2535, 2.0241, 1.57309),
        (-13.5326, 3.6175, 1.80518),
        (4.4917, d8, None),
        (16.4934, 2.8, 1.48749),
        (-8.7881, d10, None),  # 10
        (0.0, 0.6, 1.51633),
        (0.0, d12, None),  # 12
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
