"""Miniature camera lens, 7 elements, 6.71 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0108, 0.00401, -0.00195, 0.0153, -0.0139, 0.00689, 0.0, 0.0),
    2: (0.0, 0.0612, -0.0625, 0.103, -0.0724, 0.0175, 0.000468, 0.0),
    3: (59.5, 0.0366, -0.0339, 0.103, -0.0971, 0.038, -0.00189, 0.0),
    4: (-0.252, 0.0336, -0.0173, 0.463, -1.5, 2.85, -2.81, 1.19),
    7: (-127000.0, -0.235, -0.243, 1.84, -4.95, 6.79, -4.62, 1.23),
    8: (-6.59, -0.248, 0.354, -0.497, 0.483, -0.228, 0.0398, 0.0),
    9: (5.38, -0.00194, 7.66e-05, 4.23e-05, 1.47e-05, 4.91e-06, 1.74e-06, 0.0),
    10: (6.78, 0.00678, 0.000809, -6.98e-05, -8.51e-05, -8.57e-06, -1.35e-05, 0.0),
    11: (-10.2, -0.031, -0.00203, -1.36e-07, 1.23e-05, 8.09e-06, 2.23e-06, 0.0),
    12: (-4720.0, -0.0162, -0.000546, -0.00158, 0.000183, 7.26e-06, -4.43e-06, 0.0),
    13: (492.0, -0.0754, 0.0625, -0.0285, 0.00754, -0.00115, 9.51e-05, -3.38e-06),
    14: (-1.29e+26, -0.136, 0.0768, -0.0234, 0.00393, -0.000325, 1.01e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.451, 0.814, 1.547),  # 1
    (27.926, 0.04, None),
    (13.68, 0.2, 1.658),
    (2.845, 0.9, None),
    (49.635, 0.2, 1.547),  # 5
    (21.092, 0.292, None),
    (72.529, 0.2, 1.547),
    (4.488, 0.802, None),
    (-4.922, 0.2, 1.547),
    (-5.156, 0.439, None),  # 10
    (-3.902, 0.3, 1.547),
    (1070.618, 0.03, None),
    (58.423, 0.653, 1.658),
    (-47.614, 0.03, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.47, None),  # 16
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
