"""Zoom lens, 20 elements, 36 to 342 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d15, d27, d30, d38
    1: (1.48, 60.0, 8.29, 5.83, 41.21, 45.32951),
    2: (36.19, 25.77, 8.17, 32.71, 35.76, 45.36827),
    3: (64.58, 2.28, 5.98, 54.7, 28.88, 45.38846),
}


def rows(d5, d14, d15, d27, d30, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (102.16, 3.2, 1.80518),  # 1
        (73.54, 9.0, 1.43387),
        (-1022.0, 0.15, None),
        (68.03, 6.0, 1.497),
        (213.51, d5, None),  # 5
        (159.06, 2.01, 1.883),
        (24.77, 8.86, None),
        (-79.05, 1.2, 1.883),
        (57.0, 3.0, 1.80518),
        (162.2, 0.2, None),  # 10
        (46.13, 7.54, 1.84666),
        (-58.03, 1.97, None),
        (-41.38, 1.38, 1.883),
        (235.52, d14, None),
        (0.0, d15, None),  # 15
        (104.1, 3.82, 1.50137),
        (-130.15, 0.1, None),
        (67.82, 4.02, 1.49388),
        (642.03, 0.1, None),
        (46.09, 5.03, 1.48749),  # 20
        (196.18, 0.99, None),
        (156.76, 3.95, 1.84666),
        (37.2, 2.96, None),
        (147.16, 3.95, 1.51118),
        (-130.0, 0.1, None),  # 25
        (72.72, 3.95, 1.51118),
        (-453.14, d27, None),
        (-95.44, 2.38, 1.883),
        (55.37, 3.08, 1.80518),
        (-4130.87, d30, None),  # 30
        (1085.72, 6.65, 1.50657),
        (-39.65, 0.1, None),
        (87.24, 5.63, 1.51118),
        (-144.28, 3.07, None),
        (-43.88, 2.56, 1.8061),  # 35
        (78.73, 0.1, None),
        (165.82, 4.5, 1.51633),
        (-80.25, d38, None),  # 38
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
