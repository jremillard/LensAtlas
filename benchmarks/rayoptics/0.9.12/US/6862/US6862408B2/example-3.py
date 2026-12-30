"""Zoom lens, 9 elements, 4.452 to 12.92 mm, f/2.82 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (21.86, 1.0, 0.73),
    2: (10.93, 1.28, 3.21),
    3: (1.7, 5.88, 7.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.52, -0.00017115, -9.18982e-07, -1.90211e-10, -2.10007e-10),
    8: (0.0, -6.24211e-05, -1.75655e-07, -3.26422e-08, 1.13753e-09),
    17: (0.0, -0.000731548, 2.8503e-07, 2.75107e-13, 2.53692e-16),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (170.13, 1.0, 1.72916),  # 1
        (23.771, 1.25, None),
        (48.101, 1.0, 1.7859),
        (6.85, 3.0, None),
        (15.108, 2.39, 1.84666),  # 5
        (75.289, d6, None),
        (0.0, 1.5, None),
        (22.807, 1.43, 1.7725),
        (-38.276, 0.1, None),
        (6.259, 3.21, 1.7859),  # 10
        (101748.729, 0.7, 1.84666),
        (4.406, 1.67, None),
        (-244.579, 1.24, 1.48749),
        (-21.974, d14, None),
        (25.0, 1.31, 1.48749),  # 15
        (-200.0, d16, None),
        (-472.65, 2.56, 1.48749),
        (-8.225, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.44, 1.54771),  # 20
        (0.0, 0.5, None),
        (0.0, 0.7, 1.51633),
        (0.0, 1.2, None),  # 23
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
