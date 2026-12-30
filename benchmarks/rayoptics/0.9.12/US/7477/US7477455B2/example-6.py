"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.38 to 5.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.41, 11.87, 2.67, 2.71),
    2: (5.36, 4.62, 7.63, 3.0),
    3: (13.56, 1.05, 8.74, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.93103e-05, 1.41326e-08, -5.09331e-10, 2.67785e-12),
    5: (0.0, 0.000386656, -6.54797e-06, 8.50232e-08, -5.5353e-10),
    6: (0.0, 9.95603e-05, 1.3768e-05, -7.49819e-07, 1.28491e-08),
    12: (0.0, -0.000545858, 1.22379e-05, 7.59866e-06, 5.06411e-08),
    13: (0.0, 0.00154261, 5.46849e-05, 2.16842e-05, -6.63966e-07),
    17: (0.0, 1.37155e-05, 2.01903e-05, -7.86764e-07, 1.23711e-08),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (83.788, 0.8, 2.0017),  # 1
        (34.386, 0.1, None),
        (23.201, 3.41, 1.76802),
        (-49.158, d4, None),
        (-21.753, 0.8, 1.83481),  # 5
        (9.62, 2.02, None),
        (42.979, 0.63, 1.883),
        (9.788, 0.91, None),
        (12.27, 2.18, 1.94595),
        (63.385, d10, None),  # 10
        (0.0, 0.1, None),
        (4.617, 2.7, 1.58913),
        (-16.133, 0.1, None),
        (5.522, 1.35, 1.59201),
        (17.954, 0.8, 2.00069),  # 15
        (3.267, d16, None),
        (18.1, 2.07, 1.7433),
        (-26.349, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
