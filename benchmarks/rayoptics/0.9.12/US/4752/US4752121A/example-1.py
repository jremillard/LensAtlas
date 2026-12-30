"""Zoom lens, 17 elements, 100 to 383 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d18, d28
    1: (12.677, 58.264, 29.021, 74.24793),
    2: (59.776, 35.229, 4.957, 74.321618),
    3: (78.003, 1.087, 20.872, 74.524573),
}


def rows(d8, d13, d18, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (133.12, 7.11, 1.51633),  # 1
        (-906.29, 0.3, None),
        (77.24, 3.04, 1.80518),
        (53.65, 10.41, 1.48749),
        (646.02, 0.49, None),  # 5
        (430.3, 2.53, 1.51633),
        (82.53, 3.73, 1.5927),
        (115.69, d8, None),
        (-388.37, 1.57, 1.6968),
        (53.83, 3.1, None),  # 10
        (-59.4, 1.47, 1.6968),
        (54.26, 3.43, 1.80518),
        (-722.7, d13, None),
        (154.3, 3.73, 1.51633),
        (-77.84, 0.19, None),  # 15
        (-824.64, 4.42, 1.51633),
        (-50.51, 1.67, 1.8061),
        (-189.02, d18, None),
        (38.72, 3.51, 1.61375),
        (74.6, 1.27, None),  # 20
        (50.37, 1.92, 1.80518),
        (26.78, 3.89, 1.62606),
        (65.44, 41.63, None),
        (79.68, 2.92, 1.51633),
        (-141.74, 2.1, None),  # 25
        (-36.61, 1.42, 1.7725),
        (69.94, 4.37, 1.6727),
        (-89.73, d28, None),  # 28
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
