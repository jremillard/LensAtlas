"""Zoom lens, 6 elements, 6.108 to 17.644 mm, f/3.24 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.68, 3.68, 4.04),
    2: (3.49, 3.69, 8.76),
    3: (0.9, 3.68, 13.77),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (2.135, -0.000315464, -1.04123e-05, -2.90693e-07),
    4: (-1.605, -0.000613441, -1.89803e-05, -5.74661e-07),
    6: (-1.07, 0.000928135, 1.60749e-05, 9.55801e-07),
    9: (0.0, 0.00277025, 8.45677e-05, 2.817e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (69.726, 0.5, 1.6935),  # 1
        (4.746, 1.96, None),
        (12.885, 1.36, 1.84666),
        (25.844, d4, None),
        (0.0, -0.5, None),  # 5
        (4.943, 3.04, 1.7432),
        (25.95, 0.5, 1.71736),
        (3.545, 1.57, 1.51633),
        (-140.225, d9, None),
        (36.103, 1.08, 1.58393),  # 10
        (157.196, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 15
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
