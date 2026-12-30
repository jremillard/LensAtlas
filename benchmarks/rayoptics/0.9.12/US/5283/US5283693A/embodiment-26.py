"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (18.055, 8.55, 36.128304),
    2: (8.471, 17.987, 36.129251),
    3: (1.5, 30.951, 36.1325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.5961e-05, -1.526e-07, 1.4008e-09, -4.7044e-12, 1.083e-14),
    3: (0.0, -8.9656e-05, 1.8076e-08, -3.0808e-09, -1.4042e-11, -2.2451e-14),
    4: (0.0, -8.3561e-05, 2.0055e-07, -7.596e-09, 5.7365e-11, -2.2853e-13),
    6: (0.0, -8.3804e-06, -3.1801e-08, 4.1529e-10, -5.6527e-12, 4.6781e-14),
    8: (0.0, 6.5119e-05, 9.9479e-08, -6.0175e-09, -3.0295e-12, -1.5496e-13),
    9: (0.0, 0.0001425, 3.2988e-07, 2.0824e-09, -1.704e-11, -4.0877e-13),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-1834.862, 1.504, 1.765),  # 1
        (18.672, 4.527, None),
        (40.685, 4.067, 1.7552),
        (140.085, d4, None),
        (0.0, 3.0, None),  # 5
        (14.143, 6.062, 1.5817),
        (-176.676, 4.309, None),
        (-57.34, 2.873, 1.84666),
        (751.654, d9, None),
        (41.872, 2.0, 1.7552),  # 10
        (34.346, d11, None),  # 11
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
