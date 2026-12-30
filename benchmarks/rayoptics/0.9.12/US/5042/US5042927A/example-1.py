"""Zoom lens, 10 elements, 82.8 to 193.13 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14, d17
    1: (2.04, 26.46, 0.5, 18.86, 40.020839),
    2: (30.72, 15.97, 9.95, 10.12, 45.490609),
    3: (41.91, 9.45, 15.36, 1.79, 61.353774),
}


def rows(d4, d7, d10, d14, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (53.18, 1.8, 1.80518),  # 1
        (38.56, 0.46, None),
        (41.07, 5.0, 1.60311),
        (-652.73, d4, None),
        (-45.4, 1.2, 1.7859),  # 5
        (40.44, 2.5, 1.80518),
        (-742.47, d7, None),
        (-323.47, 1.21, 1.84666),
        (76.33, 4.2, 1.51633),
        (-28.78, d10, None),  # 10
        (30.62, 3.6, 1.53172),
        (-90.86, 0.67, None),
        (-47.34, 1.2, 1.80518),
        (-80.98, d14, None),
        (-89.47, 2.8, 1.84666),  # 15
        (-20.36, 1.2, 1.8061),
        (40.052, d17, None),  # 17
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
