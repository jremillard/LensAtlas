"""Projection lens for a television tube, 67.1 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (687.2311, 23.88),
    2: (772.4752, 23.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.2298e-06, -9.9587e-10, 8.9925e-14, 8.8128e-17, 1.5957e-20, -6.2014e-24),
    2: (0.0, -1.005e-06, 5.4724e-10, -1.0328e-13, 1.0912e-15, -7.8095e-19, 1.7139e-22),
    3: (0.0, 1.2975e-06, 4.6849e-10, -6.8257e-14, -3.0102e-17, -6.0051e-22, -2.9973e-24),
    4: (0.0, 3.9001e-07, -7.5235e-10, 1.1379e-13, 1.9801e-17, 1.1792e-20, -5.4463e-24),
    8: (0.0, 2.0724e-06, 1.0003e-09, -1.2379e-12, 3.7628e-16, 6.9378e-19, -4.9507e-22),
    9: (0.0, 2.5733e-06, -5.7329e-10, 2.1886e-13, -6.1474e-16, -7.3049e-19, 4.8423e-22),
    11: (0.0, -6.0886e-07, -3.2887e-09, 1.0661e-11, -1.6754e-14, -1.0759e-17, -2.0292e-21),
    12: (0.0, -1.3415e-07, 2.2549e-09, -5.1248e-12, 9.4682e-15, -8.6153e-18, 3.7008e-21),
    13: (0.0, -9.9693e-06, 2.3092e-08, -4.332e-11, 3.7847e-14, -1.2863e-17, -8.4506e-22),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (77.244, 8.0, 1.59495),  # 1
        (141.1455, 8.5449, None),
        (-137.4052, 10.0, 1.49354),
        (-117.3871, -3.3, None),
        (0.0, 3.8, None),  # 5
        (69.0, 20.0, 1.64129),
        (-166.7425, 0.5, None),
        (-157.4535, 6.0, 1.49354),
        (-264.4856, 2.06896, None),
        (0.0, 4.0, None),  # 10
        (-271.4059, 7.0, 1.49354),
        (-86.5622, d12, None),
        (-41.2206, 4.0, 1.49354),
        (-38.7, 9.0, 1.433),
        (0.0, 13.1, 1.566),  # 15
        (-350.0, 0.00089, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
