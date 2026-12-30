"""Zoom lens, 12 elements, 4.7 to 44.7 mm, f/3.48 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19, d21
    1: (0.6, 16.6, 3.89, 3.09, 1.022053),
    2: (6.99, 4.97, 2.65, 9.58, 1.015896),
    3: (15.58, 1.08, 13.05, 4.14, 1.0111),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 2.099e-05, -1.023e-08, -4.469e-10, 5.242e-12, -2.257e-14),
    16: (0.0, -0.006147, -0.0007521, 1.299e-05, -8.256e-06, 0.0),
    17: (0.0, -0.004454, -0.0006724, 3.996e-05, 0.0, 0.0),
    18: (0.0, -0.001158, 3.294e-05, -4.467e-06, 0.0, 0.0),
    19: (0.0, -0.00111, 2.548e-05, -3.541e-06, 1.106e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (15.623, 0.7, 1.92286),  # 1
        (13.481, 0.01, 1.514),
        (13.481, 3.9, 1.496997),
        (-111.308, d4, None),
        (-119.829, 0.7, 1.903658),  # 5
        (6.002, 2.96, None),
        (-23.074, 0.55, 1.516798),
        (7.351, 0.01, 1.514),
        (7.351, 1.77, 1.92286),
        (28.344, d10, None),  # 10
        (0.0, 0.5, None),
        (3.98, 4.11, 1.516798),
        (-10.0, 0.01, 1.514),
        (-10.0, 0.5, 1.805181),
        (25.752, 0.53, None),  # 15
        (7.854, 1.03, 1.903658),
        (7.493, d17, None),
        (59.997, 1.36, 1.496997),
        (-21.451, d19, None),
        (0.0, 1.5, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
