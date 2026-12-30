"""Projection system with a curved mirror, 11 lenses, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.14  # no value depends on it

POSITIONS = {  # d17, d19, d21, d22
    1: (5.808, 7.587, 60.119, -376.756),
    2: (5.652, 7.614, 60.247, -305.59),
    3: (5.946, 7.552, 60.016, -503.072),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, 2.6279e-05, 7.5019e-08, 1.8515e-10, 0.0, 0.0, 0.0),
    9: (0.0, 4.8641e-05, -1.6686e-08, -1.7012e-09, 0.0, 0.0, 0.0),
    18: (0.0, -0.00022504, 1.7238e-06, -1.5666e-08, 0.0, 0.0, 0.0),
    19: (0.0, -0.00023357, 2.9542e-06, -1.5173e-08, 0.0, 0.0, 0.0),
    20: (-0.52745, 0.00015923, 1.5304e-06, -4.5527e-09, 0.0, 0.0, 0.0),
    21: (0.0, 4.8134e-05, -4.5729e-07, 1.9175e-09, -5.453e-12, 0.0, 0.0),
    22: (-0.60293, 3.0133e-06, -1.7929e-09, 1.6901e-12, -7.3894e-16, 3.3042e-20, 6.1366e-23),
}  # fmt: skip


def rows(d17, d19, d21, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 22.92, 1.51633),  # 1
        (0.0, 1.0, None),
        (41.478, 5.195, 1.92286),
        (-44.377, 0.15, None),
        (38.163, 6.0, 1.497),  # 5
        (-18.859, 1.0, 1.92286),
        (25.459, 0.15, None),
        (12.5, 6.166, 1.497),
        (-100.333, 2.294, None),
        (11.483, 5.5, 1.48749),  # 10
        (-11.328, 1.0, 2.001),
        (8.663, 4.5, 1.92286),
        (-24.491, 1.051, None),
        (0.0, 4.0, None),
        (-24.932, 1.0, 2.001),  # 15
        (13.443, 3.0, 1.84666),
        (-30.427, d17, None),
        (14.32, 3.5, 1.53116),
        (34.843, d19, None),
        (-9.588, 2.0, 1.53116),  # 20
        (-101.953, d21, None),
        (-29.99, d22, "mirror"),  # 22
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
