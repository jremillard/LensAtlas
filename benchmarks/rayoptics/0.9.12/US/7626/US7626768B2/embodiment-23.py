"""Zoom lens, 7 elements, 6.8 to 19.37 mm, f/1.96 to 3.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (13.86, 7.86, 0.68, 0.504515),
    2: (6.06, 8.79, 3.62, 0.498819),
    3: (1.15, 11.95, 6.5, 0.507855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000742964, -4.04783e-05, 1.26829e-06, -1.90846e-08, 1.16409e-10),
    2: (0.0, 0.000552326, -3.65061e-05, -2.2848e-07, 4.86906e-08, -1.01645e-09),
    7: (0.0, -0.00040887, 3.39731e-08, -1.70352e-08, 2.20197e-10, 0.0),
    8: (0.0, 0.000561347, -2.7854e-06, 9.62261e-08, 0.0, 0.0),
    14: (0.0, -0.000190958, 3.43699e-05, -5.10868e-06, 3.20611e-07, -7.42682e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (16.22, 0.72, 1.81474),  # 1
        (6.214, 3.26, None),
        (10.545, 1.62, 1.84666),
        (26.619, 1.7, None),
        (-10.396, 0.6, 1.5924),  # 5
        (-114.194, d6, None),
        (6.997, 2.58, 1.56907),
        (-15.232, 1.0, None),
        (15.438, 0.6, 1.84666),
        (6.905, 2.1, None),  # 10
        (-44.097, 1.55, 1.48749),
        (-7.771, d12, None),
        (-7.917, 0.8, 1.5247),
        (-12.408, d14, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
        (0.0, d18, None),  # 18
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
