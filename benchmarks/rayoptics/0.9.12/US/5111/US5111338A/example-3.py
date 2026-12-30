"""Zoom lens, 12 elements, 28.89 to 135.99 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d19, d25
    1: (51.68, 1.01, 12.56, 8.173061),
    2: (13.34, 3.7, 3.56, 37.071679),
    3: (1.01, 0.98, 0.95, 76.218566),
}


def rows(d4, d15, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (157.33, 1.84, 1.8061),  # 1
        (25.25, 6.03, None),
        (29.24, 4.79, 1.68893),
        (53.09, d4, None),
        (51.79, 2.36, 1.51633),  # 5
        (-763.3, 0.09, None),
        (22.29, 2.74, 1.48749),
        (53.46, 0.09, None),
        (18.53, 3.22, 1.48749),
        (53.83, 2.83, None),  # 10
        (0.0, 2.04, None),
        (-2199.62, 1.26, 1.834),
        (15.97, 1.22, None),
        (36.17, 2.98, 1.56384),
        (-55.7, d15, None),  # 15
        (34.64, 2.88, 1.53172),
        (-32.42, 0.07, None),
        (-41.65, 0.77, 1.8061),
        (113.33, d19, None),
        (161.11, 3.63, 1.64769),  # 20
        (-32.76, 3.91, None),
        (-22.67, 1.34, 1.71299),
        (-94.1, 0.6, None),
        (-61.2, 1.67, 1.6968),
        (70.58, d25, None),  # 25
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
