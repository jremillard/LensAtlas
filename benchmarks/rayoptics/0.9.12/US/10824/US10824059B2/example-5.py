"""Projection system with a curved mirror, 7 lenses, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.14  # no value depends on it

POSITIONS = {  # d11, d13, d15, d16
    1: (29.955, 9.49, 129.0, -376.756),
    2: (29.306, 9.586, 129.554, -306.271),
    3: (30.787, 9.394, 128.265, -503.064),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    3: (0.0, 0.0, 0.00010613, 0.0, 2.3054e-07, 0.0, -9.3474e-10, 0.0, 6.8572e-12, 0.0, 0.0),
    4: (0.0, 0.0, 9.2392e-05, 0.0, 4.4605e-07, 0.0, -1.2445e-09, 0.0, 1.3931e-11, 0.0, 0.0),
    12: (0.0, 0.0, -0.00012591, 0.0, -2.0326e-07, 0.0, 4.0089e-09, 0.0, -7.0349e-12, 0.0, 0.0),
    13: (0.0, 0.0, -0.00010691, 0.0, 1.8193e-07, 0.0, 1.1177e-09, 0.0, -3.6568e-13, 0.0, 0.0),
    14: (-1.0, -0.00021271, 3.9331e-05, -1.5372e-06, 2.4381e-07, 1.4585e-08, -3.1734e-09, 5.8452e-11, 2.0366e-12, 0.0, 0.0),
    15: (0.0, -0.0002021, -1.7266e-05, 2.7738e-07, -1.1949e-07, 1.5406e-09, 8.2651e-12, -2.332e-12, -2.1941e-13, 2.0247e-14, 1.8615e-16),
    16: (-2.51308, -2.8104e-05, 3.2554e-07, -7.5845e-08, 1.9325e-09, -9.4264e-12, -1.9227e-13, 0.0, 2.804e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d11, d13, d15, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 22.92, 1.51633),  # 1
        (0.0, 1.0, None),
        (-36185.342, 4.0, 1.53116),
        (-42.399, 0.1, None),
        (22.163, 7.0, 1.497),  # 5
        (-30.801, 1.5, 2.00069),
        (-69.549, 24.975, None),
        (0.0, 3.0, None),
        (-53.215, 4.0, 1.59551),
        (-12.839, 1.0, 2.001),  # 10
        (-18.719, d11, None),
        (222.683, 4.0, 1.53116),
        (-35.444, d13, None),
        (-78.648, 2.0, 1.53116),
        (26.33, d15, None),  # 15
        (-34.762, d16, "mirror"),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
