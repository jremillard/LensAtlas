"""Projection zoom lens, 12 elements, 18.21 to 29.11 mm, f/1.48 to 1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.91  # no value depends on it

POSITIONS = {  # d6, d8, d10, d13, d15, d20
    1: (13.158, 13.503, 20.819, 0.8, 8.153, 0.6),
    2: (4.431, 0.8, 19.451, 15.35, 8.443, 8.558),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.1744, 2.75917e-05, -5.26305e-08, 9.58178e-11, -7.52712e-14, -1.4922e-17, 7.11413e-20),
    2: (0.243, 4.92342e-05, -8.32432e-08, 1.54424e-10, -1.01681e-13, -1.02493e-16, 2.36925e-19),
    14: (0.0, -0.000102509, 3.86744e-07, 2.52239e-10, -1.44688e-11, 5.82186e-14, -2.64717e-17),
    15: (0.0, -0.000115327, 4.05831e-07, 1.15118e-09, -3.32133e-11, 1.84162e-13, -3.27692e-16),
}  # fmt: skip


def rows(d6, d8, d10, d13, d15, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-31.353, 3.8, 1.5311),  # 1
        (-32.336, 0.25, None),
        (138.17, 1.6, 1.48749),
        (23.655, 9.717, None),
        (-47.03, 1.2, 1.497),  # 5
        (48.1, d6, None),
        (90.93, 4.33, 1.834),
        (-131.34, d8, None),
        (53.8, 4.0, 1.51633),
        (-445.0, d10, None),  # 10
        (54.53, 7.4, 1.53775),
        (-27.31, 1.3, 1.8061),
        (-42.38, d13, None),
        (39.94, 1.9, 1.80625),
        (18.755, d15, None),  # 15
        (-18.175, 1.1, 1.72047),
        (85.86, 8.2, 1.497),
        (-23.02, 0.15, None),
        (358.6, 6.47, 1.7432),
        (-33.52, d20, None),  # 20
        (42.6, 8.55, 1.48749),
        (-472.2, 2.0, None),
        (0.0, 28.0, 1.5168),
        (0.0, 10.628, None),  # 24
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
