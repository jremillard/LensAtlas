"""Zoom lens, 8 elements, 1 to 2 mm, f/2.8 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d14, d16, d18
    1: (1.61, 0.16, 0.61, 0.71, 0.161284),
    2: (0.69, 0.17, 1.37, 0.56, 0.161666),
    3: (0.24, 0.02, 2.19, 0.39, 0.169362),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0996885, -0.0604851, -0.0168705, -0.0996772),
    8: (0.0, -0.0399941, 0.00949301, 0.0, 0.0),
    15: (0.0, -0.0293506, 0.135493, -0.310661, 0.261388),
}  # fmt: skip


def rows(d6, d7, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (7.625, 0.21, 1.6747),  # 1
        (1.032, 0.25, None),
        (2.876, 0.1, 1.72825),
        (1.337, 0.16, None),
        (1.581, 0.29, 1.84666),  # 5
        (6.249, d6, None),
        (0.0, d7, None),
        (1.012, 0.38, 1.6935),
        (-4.616, 0.03, None),
        (-1.688, 0.14, 1.51633),  # 10
        (0.958, 0.13, None),
        (11.676, 0.08, 1.84666),
        (0.974, 0.35, 1.772499),
        (-1.596, d14, None),
        (2.569, 0.25, 1.58313),  # 15
        (-15.834, d16, None),
        (0.0, 0.48, 1.51633),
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
