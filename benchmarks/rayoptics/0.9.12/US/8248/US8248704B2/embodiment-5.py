"""Zoom lens, 14 elements, 1 to 99.72 mm, f/2.02 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d17, d20
    1: (0.55, 17.88, 1.54, 6.04),
    2: (13.84, 4.59, 5.71, 1.87),
    3: (17.17, 1.27, 0.6, 6.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.75343, -0.00136674, 0.000147635, -5.59185e-06, 7.29269e-08),
    14: (-0.966373, 0.00036537, 0.000152783, -5.96449e-06, 0.0),
    20: (-46.602, 0.014005, -0.00536914, 0.000961917, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (28.17, 0.58, 1.84666),  # 1
        (12.607, 2.2, 1.497),
        (-224.136, 0.08, None),
        (12.719, 1.57, 1.834),
        (36.393, d5, None),  # 5
        (11.033, 0.27, 1.883),
        (1.644, 0.8, None),
        (-4.381, 0.27, 1.883),
        (5.849, 0.08, None),
        (4.048, 1.03, 1.94595),  # 10
        (-236.991, d11, None),
        (0.0, 0.24, None),
        (8.048, 1.5, 1.58313),
        (-7.802, 0.09, None),
        (470.053, 1.29, 1.56384),  # 15
        (-4.008, 0.27, 1.92286),
        (-5.918, d17, None),
        (-4.475, 0.9, 1.6668),
        (-2.202, 0.38, 1.58313),
        (6.847, d20, None),  # 20
        (14.338, 0.55, 1.48749),
        (-15.593, 0.08, None),
        (4.789, 0.33, 1.84666),
        (2.548, 0.2, None),
        (3.409, 0.75, 1.6968),  # 25
        (-8.949, 1.1, None),
        (0.0, 1.04, 1.51633),
        (0.0, 1.02, None),  # 28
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
