"""Zoom lens, 13 elements, 4.33 to 152.52 mm, f/3.5 to 5.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d24, d26
    1: (0.78, 32.35, 9.8, 2.69, 3.78, 8.24, 0.535261),
    2: (15.56, 13.63, 1.04, 9.67, 5.19, 10.41, 0.526516),
    3: (61.89, 1.12, 0.51, 7.43, 14.18, 6.17, 0.551751),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.118186, -2.29486e-05, 9.60724e-07, 1.5701e-07, 2.62605e-10),
    14: (455.788, 0.000191119, 4.23256e-06, 1.38735e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (97.666, 1.3, 1.8061),  # 1
        (45.645, 5.82, 1.497),
        (-753.469, 0.18, None),
        (44.267, 4.23, 1.60311),
        (169.632, d5, None),  # 5
        (74.581, 0.7, 1.83481),
        (8.461, 5.55, None),
        (-31.973, 0.55, 1.7725),
        (26.091, 0.2, None),
        (17.445, 2.15, 1.92286),  # 10
        (94.135, d11, None),
        (0.0, d12, None),
        (9.546, 3.03, 1.55332),
        (-131.855, 2.5, None),
        (24.58, 0.55, 1.64769),  # 15
        (9.271, 0.33, None),
        (13.889, 0.5, 1.84666),
        (9.931, 1.96, 1.51633),
        (-32.77, d19, None),
        (-41.168, 0.7, 1.48749),  # 20
        (17.486, d21, None),
        (18.316, 2.36, 1.83481),
        (-29.617, 0.45, 1.94595),
        (-94.215, d24, None),
        (0.0, 0.6, 1.51633),  # 25
        (0.0, d26, None),  # 26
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
