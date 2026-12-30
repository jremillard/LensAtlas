"""Zoom lens, 11 elements, 6.83 to 19.54 mm, f/3.6 to 4.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d26
    1: (0.6, 6.549, 6.676, 1.632, 0.99583),
    2: (4.166, 2.982, 4.289, 4.019, 0.99192),
    3: (6.649, 0.5, 2.016, 6.291, 0.95411),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.68516e-05, 3.06406e-06, -2.04971e-07, 2.88123e-09),
    6: (0.0, 3.44007e-05, 3.18929e-06, -2.44248e-07, 4.3025e-09),
    12: (0.0, -2.21211e-05, 2.03278e-05, -1.41299e-06, 2.05676e-07),
    13: (0.0, 0.000258952, 2.79247e-05, -2.37181e-06, 2.70745e-07),
    15: (0.0, -0.000229359, 6.4537e-06, -1.22235e-06, 6.20922e-08),
    21: (0.0, -5.46399e-05, 1.23335e-06, 2.68354e-07, -7.37017e-09),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (26.824, 0.8, 1.92286),  # 1
        (10.61, 1.692, None),
        (0.0, 10.04, 1.835),
        (0.0, 0.3, None),
        (12.806, 2.247, 1.6935),  # 5
        (-22.355, d6, None),
        (160.098, 0.5, 1.835),
        (7.112, 0.863, None),
        (-10.046, 0.45, 1.835),
        (8.69, 1.123, 1.92286),  # 10
        (167.317, d11, None),
        (10.47, 1.468, 1.6935),
        (-20.925, 1.0, None),
        (0.0, d14, None),
        (10.551, 1.778, 1.58313),  # 15
        (-8.678, 0.5, 1.84666),
        (-15.262, d17, None),
        (290.056, 0.5, 1.84666),
        (4.274, 1.616, 1.48749),
        (12.116, 3.3, None),  # 20
        (9.938, 1.5, 1.82121),
        (42.003, 2.25, None),
        (0.0, 1.0, 1.5168),
        (0.0, 1.12, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
