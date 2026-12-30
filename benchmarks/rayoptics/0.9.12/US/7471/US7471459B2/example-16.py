"""Zoom lens, 6 elements, 6.615 to 19.116 mm, f/3.48 to 5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (13.28, 3.16, 5.29),
    2: (4.15, 3.09, 9.64),
    3: (0.9, 3.96, 13.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.086, 0.000962928, 5.95705e-06, 3.29554e-07, 1.16736e-09),
    6: (-0.954, 0.00131409, 2.98474e-05, 4.67221e-06, -3.7704e-07),
    9: (0.0, 0.00373309, 0.000531664, -3.88576e-05, 1.32383e-05),
    10: (0.0, -0.000215582, 2.64093e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (23.044, 1.0, 1.8061),  # 1
        (4.637, 1.67, None),
        (6.786, 1.58, 2.00069),
        (10.0, d4, None),
        (0.0, -0.5, None),  # 5
        (4.414, 2.63, 1.7432),
        (10.0, 0.5, 1.80518),
        (3.572, 1.06, 1.58313),
        (9.779, d9, None),
        (12.767, 1.2, 1.52511),  # 10
        (450.005, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 15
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
