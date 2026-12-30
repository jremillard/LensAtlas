"""Zoom lens, 24 elements, 9.5 to 950 mm, f/1.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.48  # no value depends on it

POSITIONS = {  # d10, d15, d18, d25
    1: (2.92, 129.68, 159.81, 3.38),
    2: (159.44, 4.36, 114.16, 17.83),
    3: (200.19, 10.0, 4.34, 81.27),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (1644.34, 1.46282e-07, 3.88377e-11, -3.91648e-14),
    16: (0.190375, 3.35748e-08, -8.83602e-11, 2.70836e-14),
    20: (321.413, 2.66554e-07, 2.30806e-11, -3.06588e-16),
    25: (-57.727, -1.23956e-07, 4.2724e-11, -3.05595e-14),
}  # fmt: skip


def rows(d10, d15, d18, d25):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (3898.065, 6.0, 1.834),  # 1
        (370.092, 2.42, None),
        (381.758, 22.91, 1.43387),
        (-734.835, 28.49, None),
        (352.903, 22.8, 1.43387),  # 5
        (-916.931, 0.25, None),
        (238.753, 17.88, 1.43387),
        (895.901, 1.2, None),
        (203.791, 10.74, 1.497),
        (318.423, d10, None),  # 10
        (2574.454, 2.5, 2.0033),
        (55.822, 12.85, None),
        (-85.716, 2.2, 1.816),
        (67.759, 9.64, 1.92286),
        (-276.494, d15, None),  # 15
        (-89.114, 1.4, 1.834),
        (115.355, 3.24, 1.95906),
        (1126.728, d18, None),
        (108.424, 12.82, 1.618),
        (-1441.652, 0.5, None),  # 20
        (259.848, 11.16, 1.72916),
        (-232.025, 0.2, None),
        (79.445, 2.5, 1.84666),
        (47.164, 23.72, 1.43875),
        (-275.299, d25, None),  # 25
        (0.0, 2.56, None),
        (-179.197, 2.0, 1.816),
        (34.001, 7.16, 1.84666),
        (211.16, 7.49, None),
        (-44.443, 2.0, 1.883),  # 30
        (139.879, 10.76, 1.62041),
        (-42.87, 19.85, None),
        (-200.0, 4.5, 1.58913),
        (-53.256, 3.51, None),
        (-3013.124, 2.0, 1.883),  # 35
        (43.281, 11.06, 1.51823),
        (-108.015, 5.0, None),
        (-247.872, 9.43, 1.48749),
        (-30.702, 2.0, 1.883),
        (-89.7, 5.0, None),  # 40
        (98.24, 8.68, 1.53172),
        (-60.625, 10.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 15.02, None),  # 45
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
