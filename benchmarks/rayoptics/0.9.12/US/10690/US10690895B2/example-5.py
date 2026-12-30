"""Zoom lens, 18 elements, 12.232 to 100.53 mm, f/4.08 to 4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.61  # no value depends on it

POSITIONS = {  # d5, d14, d15, d25, d28
    1: (0.6, 30.55, 10.0, 1.7, 5.825),
    2: (21.709, 8.755, 4.7, 10.085, 9.984),
    3: (52.56, 1.0, 1.5, 16.19, 13.124),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.8364e-06, 1.6908e-07, -1.0182e-09, 2.9041e-12, -3.3911e-15),
    7: (0.0, -2.209e-05, 2.2977e-07, -9.9659e-10, 9.5578e-12, -4.0453e-14),
    16: (0.0, -1.1596e-05, -1.4295e-07, 1.2772e-09, -1.4071e-11, 0.0),
    17: (0.0, 1.8764e-05, -1.4606e-07, 1.2128e-09, -1.3563e-11, 0.0),
    25: (0.0, 8.8921e-06, 8.7418e-09, -3.1606e-10, 6.3295e-12, -3.882e-14),
    29: (0.0, 5.3025e-06, 3.9054e-08, -4.7497e-12, -1.9075e-13, 7.9584e-16),
}  # fmt: skip


def rows(d5, d14, d15, d25, d28):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (103.528, 2.1, 1.90366),  # 1
        (66.407, 7.069, 1.497),
        (-1175.958, 0.15, None),
        (55.99, 5.41, 1.497),
        (218.62, d5, None),  # 5
        (547.313, 1.5, 1.8061),
        (14.637, 6.141, None),
        (-47.513, 1.1, 1.883),
        (31.696, 0.0, None),
        (31.696, 3.987, 1.72825),  # 10
        (-44.962, 2.095, None),
        (-16.749, 1.0, 1.497),
        (55.628, 2.688, 1.91082),
        (-63.523, d14, None),
        (0.0, d15, None),  # 15
        (23.283, 3.762, 1.58313),
        (-467.386, 1.736, None),
        (32.536, 4.58, 1.497),
        (-40.128, 0.157, None),
        (89.775, 1.0, 1.883),  # 20
        (14.365, 3.13, 1.497),
        (30.877, 1.2, None),
        (24.456, 0.9, 1.85478),
        (16.41, 5.2, 1.58313),
        (-45.111, d25, None),  # 25
        (871.626, 0.9, 1.72),
        (10.464, 3.338, 1.8081),
        (15.385, d28, None),
        (35.348, 10.327, 1.497),
        (-16.421, 1.3, 1.90366),  # 30
        (-25.684, 15.233, None),  # 31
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
