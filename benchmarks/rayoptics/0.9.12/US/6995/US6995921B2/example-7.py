"""Zoom lens, 9 elements, 5.97 to 16.88 mm, f/2.62 to 4.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d17, d19
    1: (18.324, 4.233, 3.711, 1.000721),
    2: (8.565, 10.511, 2.702, 1.000711),
    3: (1.87, 18.688, 2.872, 0.9999708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000307826, -4.85834e-06, 4.79994e-08, -5.13369e-09, 1.31874e-10, -4.44648e-12, 1.00002e-13, -1.19017e-15),
    9: (0.0, -0.000110644, 2.90173e-07, -1.07103e-07, 2.85402e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 9.10913e-05, 3.24177e-07, -1.34026e-07, -3.59634e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -2.67179e-05, 5.31764e-06, -2.07797e-07, 3.28298e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (54.532, 1.2, 1.7725),  # 1
        (10.209, 1.09, None),
        (14.6, 1.2, 1.8061),
        (7.065, 3.78, None),
        (14.523, 3.36, 1.72825),  # 5
        (-44.901, 1.0, 1.834),
        (81.338, d7, None),
        (0.0, 1.0, None),
        (9.194, 1.88, 1.7725),
        (93.845, 1.06, None),  # 10
        (10.47, 1.92, 1.84666),
        (4.363, 2.43, 1.62041),
        (6.058, 0.56, None),
        (26.925, 1.49, 1.48749),
        (-30.209, d15, None),  # 15
        (21.154, 2.17, 1.5168),
        (-34.512, d17, None),
        (0.0, 1.43, 1.5168),
        (0.0, d19, None),  # 19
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
