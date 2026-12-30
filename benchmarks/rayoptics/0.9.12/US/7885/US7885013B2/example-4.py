"""Zoom lens, 9 elements, 5.08 to 49.11 mm, f/3.26 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d8, d14, d17
    1: (0.18, 16.03, 2.8, 4.06),
    2: (3.43, 12.2, 7.97, 3.46),
    3: (8.19, 8.42, 12.29, 2.81),
    4: (12.76, 5.75, 15.17, 3.4),
    5: (16.17, 1.75, 16.59, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.92624e-06, -4.15511e-09, -1.07707e-10, 6.92597e-13),
    4: (9.661, -5.69038e-06, -7.03182e-07, 2.57624e-08, -2.53661e-10),
    5: (0.42, 7.7142e-05, 6.38529e-06, -3.31172e-07, 4.46651e-09),
    8: (-1.493, -0.000379273, -4.05713e-06, 2.48706e-07, -9.23062e-09),
    10: (1.109, -0.00112706, -3.54246e-05, -1.41383e-06, -7.53254e-08),
    11: (-6.647, 0.000314775, -7.34049e-06, 8.54655e-07, 3.16244e-08),
    15: (0.0, 7.18255e-05, -2.29705e-06, 0.0, 0.0),
    16: (0.0, 0.000137632, -3.98775e-06, 3.38066e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (24.339, 0.8, 2.0017),  # 1
        (17.11, 3.62, 1.7725),
        (-202.575, d3, None),
        (-177.74, 0.8, 1.83481),
        (6.95, 2.59, None),  # 5
        (-163.766, 1.61, 2.10225),
        (-18.781, 0.8, 1.83481),
        (50.365, d8, None),
        (0.0, 0.3, None),
        (5.888, 2.49, 1.6935),  # 10
        (-20.595, 0.13, None),
        (5.424, 1.46, 1.497),
        (32.252, 0.78, 2.0033),
        (3.641, d14, None),
        (27.021, 2.98, 1.7433),  # 15
        (-14.981, 0.0, None),
        (0.0, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
print(json.dumps(out))
