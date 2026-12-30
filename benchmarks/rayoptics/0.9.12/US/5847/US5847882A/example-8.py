"""Zoom lens, 14 elements, 1 to 19.89 mm, f/1.65 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d29
    1: (0.22, 6.68, 0.52, 2.87, 1.097461),
    2: (5.2, 1.7, 2.39, 1.0, 1.088797),
    3: (6.61, 0.29, 0.52, 2.87, 1.0933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-0.518006, 0.000288359, 0.000163206, 8.64643e-05, -4.65602e-05),
}  # fmt: skip


def rows(d6, d12, d18, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.031, 0.29, 1.846659),  # 1
        (7.255, 0.17, None),
        (10.275, 0.71, 1.603112),
        (-73.155, 0.05, None),
        (5.592, 0.91, 1.603112),  # 5
        (56.632, d6, None),
        (12.094, 0.15, 1.882997),
        (1.481, 0.53, None),
        (-2.118, 0.15, 1.804),
        (6.456, 0.21, None),  # 10
        (5.707, 0.44, 1.846659),
        (-5.707, d12, None),
        (0.0, 0.32, None),
        (25.382, 0.64, 1.719995),
        (-4.947, 0.05, None),  # 15
        (6.79, 1.18, 1.719995),
        (-2.463, 0.17, 1.846659),
        (-9.436, d18, None),
        (-3.313, 0.49, 1.846659),
        (-2.086, 0.17, 1.603112),  # 20
        (5.636, d21, None),
        (9.117, 0.74, 1.583126),
        (-3.865, 0.05, None),
        (2.938, 0.15, 1.846659),
        (1.509, 0.02, None),  # 25
        (1.542, 0.98, 1.518229),
        (24.557, 0.49, None),
        (0.0, 0.91, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
