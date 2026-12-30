"""Projection system with an image inside, 16 lenses, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d21, d28, d32, d34
    1: (0.891, 1.25, 13.989, 500.0),
    2: (0.964, 1.149, 14.017, 411.8),
    3: (0.8, 1.157, 13.922, 662.0),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-1.0, 0.0, -8.8082e-06, 0.0, -4.503e-08, 0.0, 1.2364e-10, 0.0, -1.0754e-12),
    20: (0.0, 0.0, 3.8303e-06, 0.0, -5.0305e-10, 0.0, -7.6798e-12, 0.0, 0.0),
    21: (6.7802, 0.0, 3.5749e-05, 0.0, -1.7894e-08, 0.0, -6.5626e-13, 0.0, 0.0),
    33: (-1.19846, -0.0003887, 3.0711e-05, -5.4961e-07, 2.977e-09, 0.0, 0.0, 0.0, 0.0),
    34: (0.0, -0.00028773, -7.115e-07, 1.4788e-07, -2.544e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d28, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 25.91, 1.5168),  # 1
        (0.0, 1.0, None),
        (43.41, 7.83, 1.85896),
        (-67.288, 0.192, None),
        (27.535, 8.5, 1.497),  # 5
        (-36.11, 1.2, 1.85896),
        (20.0, 7.0, 1.497),
        (-109.788, 15.101, None),
        (0.0, 18.465, None),
        (109.217, 4.5, 1.6968),  # 10
        (-42.015, 5.313, None),
        (-16.41, 1.5, 1.78472),
        (-2408.092, 14.086, None),
        (-68.481, 8.5, 1.834),
        (-31.651, 0.1, None),  # 15
        (105.227, 7.4, 1.883),
        (-263.323, 28.003, None),
        (0.0, 69.0, None),
        (0.0, 23.0, None),
        (90.436, 5.0, 1.50941),  # 20
        (-101.443, d21, None),
        (44.575, 15.44, 1.497),
        (-75.925, 0.1, None),
        (30.268, 10.893, 1.497),
        (96.326, 0.1, None),  # 25
        (25.0, 14.2, 1.618),
        (-49.779, 1.2, 1.84666),
        (71.453, d28, None),
        (18.443, 3.789, 1.497),
        (22.46, 13.277, None),  # 30
        (-11.569, 2.0, 1.603),
        (-37.635, d32, None),
        (-21.513, 2.771, 1.50941),
        (262.355, d34, None),  # 34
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
