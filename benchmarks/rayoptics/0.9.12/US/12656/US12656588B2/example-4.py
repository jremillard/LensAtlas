"""Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/2.27 to 3.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20, d25, d29
    1: (30.603, 26.886, 3.929, 18.465, 1.0, 0.8, 13.50489),
    2: (5.237, 1.0, 29.287, 4.152, 15.0, 26.869, 13.71555),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-97.566, 3.76858e-05, -6.581672e-08, 9.589515e-11, -3.498563e-14, -5.631346e-17, 8.656675e-21, 9.413949e-23, 7.531863e-26, -2.617119e-28),
    4: (-22.066, 3.985965e-05, -7.538673e-08, 1.173785e-10, -1.063416e-13, 2.897087e-17, 1.509401e-19, -1.24563e-22, -5.816333e-25, 5.823841e-28),
    16: (-5.817, -5.523879e-05, 7.121823e-08, -1.049723e-10, -5.240867e-12, 4.665867e-14, -1.367595e-16, 9.9041e-29, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (129.265, 2.683, 1.6471),  # 1
        (29.552, 6.011, None),
        (136.963, 3.0, 1.535),
        (67.444, 19.895, None),
        (-123.457, 2.0, 1.497),  # 5
        (77.741, d6, None),
        (286.209, 4.742, 1.5868),
        (-208.365, 0.8, None),
        (109.846, 11.993, 1.7342),
        (-43.346, 1.424, 1.8),  # 10
        (-145.597, d11, None),
        (43.31, 9.496, 1.497),
        (-200.104, d13, None),
        (175.354, 3.0, 1.497),
        (32.849, d15, None),  # 15
        (-26.275, 1.4, 1.5831),
        (-223.455, 1.072, None),
        (106.6, 1.2, 1.7297),
        (46.015, 6.956, 1.497),
        (-22.604, d20, None),  # 20
        (-50.951, 5.817, 1.7333),
        (34.018, 5.968, 1.497),
        (181.976, 0.5, None),
        (77.58, 7.13, 1.7608),
        (-59.54, d25, None),  # 25
        (208.297, 8.581, 1.497),
        (-68.935, 5.1, None),
        (0.0, 35.54, 1.5168),
        (0.0, d29, None),  # 29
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
print(json.dumps(out))
