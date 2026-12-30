"""Zoom lens, 11 elements, 18.623 to 28.78 mm, f/3.45 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (1.1, 0.348, 4.192, 3.799809),
    2: (0.507, 4.633, 0.5, 3.799747),
}


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, None),  # 1
        (0.0, 1.0, 1.51633),
        (0.0, 3.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, 3.2, None),  # 5
        (0.0, 1.0, 1.79952),
        (0.0, d7, None),
        (10.7948, 3.07, 1.51633),
        (24.0284, d9, None),
        (0.0, 7.46, 1.54869),  # 10
        (0.0, 1.0, None),
        (-18.3118, 0.8, 1.883),
        (17.2749, d13, None),
        (0.0, 2.827, 1.72916),
        (-14.8762, 0.2, None),  # 15
        (37.9947, 2.5, 1.72916),
        (-72.0119, 0.2, None),
        (9.3403, 2.9503, 1.72916),
        (34.9521, 0.97, 1.84666),
        (10.7435, 1.87, None),  # 20
        (0.0, 10.5, 1.54869),
        (0.0, d22, None),  # 22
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
