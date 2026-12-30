"""Projection zoom lens, 16 elements, 17.07 to 22.18 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.85  # no value depends on it

POSITIONS = {  # d6, d8, d11, d13, d15, d16, d19, d22, d27
    1: (11.766, 4.473, 69.726, 4.096, 14.458, 11.941, 2.0, 3.351, 2.078),
    2: (11.766, 4.473, 52.162, 10.012, 21.25, 7.578, 2.0, 4.287, 10.362),
    3: (11.766, 4.473, 34.853, 18.45, 26.982, 1.5, 4.855, 4.092, 16.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.2232e-06, -1.252e-09, 7.7393e-13, -2.6304e-16, 5.868e-20),
    3: (0.0, -3.0924e-06, 9.544e-10, 9.433e-13, -1.7525e-15, 8.9021e-19),
}  # fmt: skip


def rows(d6, d8, d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (227.8794, 4.35, 1.51633),  # 1
        (79.985, 15.0, None),
        (66.8497, 2.6, 1.713),
        (27.5965, 15.7, None),
        (-52.8286, 2.0, 1.497),  # 5
        (50.8683, d6, None),
        (-122.217, 2.0, 1.744),
        (243.6367, d8, None),
        (100.5865, 2.3, 1.92286),
        (58.3826, 11.2, 1.673),  # 10
        (-53.5108, d11, None),
        (72.7271, 3.3, 1.58913),
        (140.7457, d13, None),
        (76.0349, 3.6, 1.80518),
        (1029.7681, d15, None),  # 15
        (0.0, d16, None),
        (450.5117, 3.7, 1.51633),
        (-40.2807, 1.3, 1.90366),
        (-68.5657, d19, None),
        (-352.9245, 1.2, 1.90366),  # 20
        (28.6885, 5.9, 1.51633),
        (-48.2408, d22, None),
        (-26.0376, 1.3, 1.90366),
        (77.5206, 5.75, 1.51633),
        (-48.123, 1.16, None),  # 25
        (267.1779, 8.75, 1.497),
        (-30.1637, d27, None),
        (89.1406, 5.0, 1.80809),
        (-223.9052, 5.0, None),
        (0.0, 37.0, 1.51633),  # 30
        (0.0, 4.0, None),
        (0.0, 19.5, 1.80518),
        (0.0, 6.96, None),  # 33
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
