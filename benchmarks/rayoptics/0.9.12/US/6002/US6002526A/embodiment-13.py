"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d13, d16, d20
    1: (2.742, 8.6, 0.5, 0.3, 23.601, 7.261984),
    2: (18.742, 6.252, 0.3, 0.5, 10.686, 37.534524),
    3: (37.742, 1.485, 0.25, 0.55, 2.5, 72.509318),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -6.6593e-07, 5.324e-09, -7.6318e-11, 4.0487e-13, -8.3815e-16),
    5: (0.0, 1.6315e-05, 5.4717e-08, -3.7022e-10, 6.5664e-13, -2.7882e-15),
    8: (0.0, 2.8423e-05, 7.2185e-08, 1.7395e-09, -1.4348e-11, 7.0147e-15),
    15: (0.0, 1.4476e-05, 5.0487e-07, -1.6441e-08, 2.326e-10, -1.7869e-14),
    17: (0.0, 1.6063e-06, -4.552e-08, 4.922e-09, -2.7445e-11, -3.9059e-14),
    18: (0.0, -1.7364e-05, -3.2086e-08, 2.713e-09, -1.5467e-12, -1.2397e-13),
}  # fmt: skip


def rows(d4, d8, d11, d13, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (33.415, 1.8, 1.84666),  # 1
        (25.158, 0.5, None),
        (27.548, 5.0, 1.5168),
        (578.59, d4, None),
        (-55.376, 1.4, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.6, 1.78472),
        (110.866, d8, None),
        (0.0, 11.0, 1.5168),
        (0.0, 0.4, None),  # 10
        (0.0, d11, None),
        (23.437, 1.735, 1.84666),
        (14.481, d13, None),
        (14.504, 4.7, 1.51728),
        (-21.733, 0.2, None),  # 15
        (0.0, d16, None),
        (-57.319, 4.3, 1.84666),
        (-23.866, 3.3, None),
        (-14.152, 1.302, 1.744),
        (148.087, d20, None),  # 20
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
