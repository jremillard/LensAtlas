"""Zoom lens, 13 elements, 6.4 to 48.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.32  # no value depends on it

POSITIONS = {  # d9, d14, d17, d21, d23, d29
    1: (0.6, 16.004, 8.01, 5.971, 2.289, 0.616813),
    2: (8.686, 7.918, 2.826, 10.208, 3.235, 0.613675),
    3: (15.204, 1.4, 0.7, 4.468, 11.102, 0.612699),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -5.6512e-05, -5.6604e-07, 7.3281e-08, -2.518e-09),
    21: (4.7848, 0.00067809, 1.2186e-05, -3.1637e-08, 3.4212e-08),
    22: (0.0, -0.00056187, -3.4494e-05, 2.1728e-06, 0.0),
    23: (0.0, -0.0011485, -6.6794e-05, 3.4933e-06, 0.0),
    24: (0.0, -0.0004248, 4.4914e-05, 3.6968e-08, -9.8922e-09),
    25: (0.0, -0.00096982, 0.00010156, -7.7594e-07, -3.4681e-08),
}  # fmt: skip


def rows(d9, d14, d17, d21, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (189.009, 0.6, 1.80518),  # 1
        (21.761, 2.75, None),
        (0.0, 13.3, 1.84666),
        (0.0, 0.4, None),
        (54.847, 0.5, 1.80518),  # 5
        (29.83, 2.31, 1.497),
        (-29.076, 0.2, None),
        (22.298, 1.94, 1.8061),
        (-549.171, d9, None),
        (-152.453, 0.5, 1.8061),  # 10
        (9.462, 1.61, None),
        (-15.011, 0.5, 1.72916),
        (10.854, 1.21, 1.92286),
        (232.903, d14, None),
        (0.0, 0.6, None),  # 15
        (13.427, 1.3, 1.58913),
        (60.851, d17, None),
        (7.701, 2.9, 1.48749),
        (18.359, 2.95, 1.80518),
        (6.223, 2.9, 1.58313),  # 20
        (57.297, d21, None),
        (14.357, 2.5, 1.607),
        (5.627, d23, None),
        (9.216, 2.3, 1.5318),
        (-31.074, 0.87, None),  # 25
        (0.0, 1.48, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),
        (0.0, d29, None),  # 29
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
