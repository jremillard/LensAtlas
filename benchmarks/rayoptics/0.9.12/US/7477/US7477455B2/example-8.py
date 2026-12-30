"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.35 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.41, 12.0, 2.68, 2.72),
    2: (5.3, 4.61, 7.64, 3.01),
    3: (13.41, 1.01, 8.8, 2.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.95805e-05, 2.91112e-08, -9.5533e-10, 5.71525e-12),
    5: (0.0, 0.000529501, -8.13711e-06, 5.21813e-08, -4.87138e-12),
    6: (0.0, 0.000209762, 2.40159e-05, -1.17146e-06, 1.57738e-08),
    12: (0.0, -0.000544839, 7.90927e-06, 7.43718e-06, -1.34862e-07),
    13: (0.0, 0.00153477, 4.249e-05, 2.22092e-05, -1.36435e-06),
    17: (0.0, 1.37155e-05, 2.75209e-05, -1.39522e-06, 2.73642e-08),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (83.788, 0.8, 2.0017),  # 1
        (34.731, 0.1, None),
        (22.985, 3.37, 1.76802),
        (-50.567, d4, None),
        (-20.487, 0.79, 1.816),  # 5
        (9.884, 2.22, None),
        (70.464, 0.63, 1.883),
        (9.646, 0.91, None),
        (12.058, 2.36, 2.0017),
        (67.597, d10, None),  # 10
        (0.0, 0.1, None),
        (4.645, 2.7, 1.58913),
        (-15.738, 0.1, None),
        (5.529, 1.38, 1.58913),
        (19.257, 0.8, 2.00069),  # 15
        (3.259, d16, None),
        (17.614, 2.07, 1.7433),
        (-29.172, d18, None),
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
