"""Zoom lens, 9 elements, 5.97 to 16.89 mm, f/2.62 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (19.29, 3.69, 4.287, 1.000339),
    2: (7.51, 8.58, 4.703, 1.000283),
    3: (1.5, 19.167, 3.046, 1.000201),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000350415, -7.96879e-06, 4.2696e-07, -2.31083e-08, 4.71718e-10, -5.88042e-13, -1.34984e-13, 1.38887e-15),
    8: (0.0, -5.40074e-05, 2.68871e-07, -4.69765e-08, 1.63234e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 4.35436e-06, -2.32623e-06, 1.07805e-07, -1.44986e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -4.43447e-05, 6.39748e-06, -2.821e-07, 4.82472e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (71.467, 1.2, 1.7725),  # 1
        (10.166, 1.29, None),
        (17.614, 1.2, 1.8061),
        (7.308, 3.72, None),
        (17.607, 2.4, 1.76182),  # 5
        (0.0, d6, None),
        (0.0, 1.0, None),
        (22.999, 1.64, 1.6935),
        (-70.369, 0.1, None),
        (6.647, 2.27, 1.80518),  # 10
        (4.284, 3.01, 1.48749),
        (217.982, 0.8, 1.8061),
        (6.876, 0.48, None),
        (22.531, 2.24, 1.48749),
        (-12.617, d15, None),  # 15
        (15.63, 2.09, 1.48749),
        (-9260.106, d17, None),
        (0.0, 1.98, 1.5168),
        (0.0, d19, None),  # 19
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
