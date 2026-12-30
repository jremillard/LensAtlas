"""Zoom lens for a digital camera, 5 elements, 7.2 to 20.9 mm, f/3.42 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (17.097, 3.0, 5.6541),
    2: (8.531, 8.031, 5.6572),
    3: (3.5, 16.594, 5.6465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00014565, 8.6451e-07, 4.3653e-08, -5.1589e-10, -8.5722e-13),
    8: (0.0, -0.0014326, -2.9125e-05, -3.9276e-07, -8.1955e-10, -1.3919e-12),
    9: (0.0, -0.00030763, 2.6092e-05, 2.5298e-07, 3.567e-10, -1.737e-14),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (35.91, 1.501, 1.781),  # 1
        (5.36, 2.31, None),
        (7.325, 2.569, 1.80518),
        (10.08, d4, None),
        (0.0, 1.5, None),  # 5
        (5.327, 4.423, 1.48749),
        (-27.754, 0.992, None),
        (-28.91, 2.022, 1.84666),
        (46.19, 1.051, None),
        (54.281, 2.135, 1.51823),  # 10
        (-135.673, d11, None),
        (0.0, 4.0, 1.5168),
        (0.0, d13, None),  # 13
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
