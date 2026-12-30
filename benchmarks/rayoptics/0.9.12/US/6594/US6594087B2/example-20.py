"""Zoom lens, 15 elements, 7.162 to 50.047 mm, f/2.03 to 2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d12, d13, d18, d21, d26
    1: (1.375, 49.9878, 20.7415, 2.75692, 7.73772, 2.75),
    2: (20.39279, 14.95968, 12.47266, 5.61404, 5.38351, 9.9048),
    3: (42.36136, 7.89768, 4.81483, 10.58915, 6.87877, 11.70852),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.0811e-05, -9.3584e-10, -9.2039e-10, 0.0),
    16: (0.0, -9.0277e-06, 2.1013e-08, -5.4554e-10, 2.6012e-12),
    24: (0.0, -1.8657e-06, 2.3003e-08, -5.0119e-10, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d18, d21, d26):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (155.9824, 1.7875, 1.84666),  # 1
        (61.8424, 11.0, 1.618),
        (-600.953, 0.275, None),
        (47.5178, 6.1875, 1.6968),
        (121.5999, d5, None),  # 5
        (119.2914, 1.375, 1.8061),
        (13.2227, 8.25, None),
        (-32.471, 1.65, 1.834),
        (39.0123, 1.375, None),
        (165.6443, 1.375, 1.57501),  # 10
        (20.0406, 7.15, 1.7552),
        (-48.8507, d12, None),
        (0.0, d13, None),
        (30.8548, 3.4375, 1.80518),
        (-89.0085, 0.2062, None),  # 15
        (38.9337, 4.4, 1.8061),
        (-94.3851, 1.375, 1.84666),
        (32.5308, d18, None),
        (-57.6645, 2.75, 1.7725),
        (-47.1601, 1.375, 1.60342),  # 20
        (30.6668, d21, None),
        (-228.3337, 1.375, 1.84666),
        (19.0716, 6.1875, 1.497),
        (-31.2823, 0.2062, None),
        (36.1622, 6.1875, 1.6935),  # 25
        (-35.8359, d26, None),
        (0.0, 23.375, 1.51633),
        (0.0, 1.375, None),
        (0.0, 2.2, 1.54771),
        (0.0, 1.375, None),  # 30
        (0.0, 1.0313, 1.523),
        (0.0, 3.2377, None),  # 32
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
