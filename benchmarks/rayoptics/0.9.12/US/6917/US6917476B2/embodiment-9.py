"""Zoom lens, 6 elements, 5.8 to 17.4 mm, f/2.7 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (15.17, 3.31, 2.41, -0.006827),
    2: (7.3, 7.03, 2.21, 0.000236),
    3: (1.9, 14.18, 1.84, -0.017282),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00029267, 7.8926e-06, 1.3e-07),
    4: (0.0, -0.00052191, 1.201e-05, -6.9884e-08),
    6: (0.0, -0.00047282, -4.9028e-06, 2.7635e-06),
    7: (0.0, 0.0004575, 9.411e-06, 2.2957e-06),
    11: (0.0, -0.00010177, 6.4984e-06, -1.3413e-07),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (268.33, 0.7, 1.804),  # 1
        (7.096, 1.7, None),
        (14.686, 1.8, 1.80518),
        (72.515, d4, None),
        (0.0, 0.5, None),  # 5
        (6.007, 1.8, 1.58313),
        (-17.088, 0.2, None),
        (9.924, 1.8, 1.834),
        (-32.841, 1.8, 1.80518),
        (3.576, d10, None),  # 10
        (20.607, 1.9, 1.6935),
        (-14.899, d12, None),
        (0.0, 2.0, 1.51633),
        (0.0, d14, None),  # 14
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
