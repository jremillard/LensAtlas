"""Zoom lens, 12 elements, 103 to 290.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d16, d21
    1: (3.0, 24.08, 0.59, 28.86, 41.015438),
    2: (27.5, 14.26, 10.42, 19.7, 50.174515),
    3: (53.0, 3.62, 21.06, 1.19, 68.63319),
}


def rows(d5, d9, d13, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (81.21, 2.7, 1.80518),  # 1
        (54.67, 8.5, 1.51633),
        (-512.46, 0.2, None),
        (83.0, 3.8, 1.48749),
        (205.0, d5, None),  # 5
        (-56.34, 1.3, 1.804),
        (32.37, 2.9, None),
        (41.26, 3.6, 1.72825),
        (-159.98, d9, None),
        (-1407.79, 1.6, 1.84666),  # 10
        (78.12, 2.63, None),
        (85.28, 5.5, 1.54739),
        (-34.65, d13, None),
        (46.4, 6.2, 1.48749),
        (-34.56, 1.4, 1.834),  # 15
        (-77.43, d16, None),
        (-2701.89, 1.0, 1.83481),
        (32.85, 1.15, None),
        (-269.56, 2.5, 1.76182),
        (-24.14, 1.0, 1.804),  # 20
        (-800.0, d21, None),  # 21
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
