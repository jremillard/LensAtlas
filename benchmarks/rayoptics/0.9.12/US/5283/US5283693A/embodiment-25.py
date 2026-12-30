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
    1: (16.128, 8.55, 36.53722),
    2: (7.66, 18.529, 36.53899),
    3: (1.5, 32.239, 36.544536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.0127e-05, -2.4652e-07, 1.7313e-09, -3.0533e-12, -3.6014e-15),
    3: (0.0, -9.6557e-05, 9.2171e-08, -3.7945e-09, -1.3683e-11, -2.8629e-14),
    4: (0.0, -8.1902e-05, 1.9514e-07, -7.7028e-09, 5.6473e-11, -2.2745e-13),
    6: (0.0, -9.6658e-06, -5.0974e-08, 4.6954e-10, -3.7076e-12, 2.003e-14),
    8: (0.0, 5.5154e-05, 5.431e-08, -7.4035e-09, -7.0122e-12, -1.1835e-13),
    9: (0.0, 0.00014378, 3.3249e-07, 2.0221e-09, -1.8426e-11, -4.2005e-13),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-168.188, 1.511, 1.765),  # 1
        (18.131, 4.725, None),
        (35.281, 4.188, 1.7552),
        (121.887, d4, None),
        (0.0, 3.0, None),  # 5
        (13.622, 6.308, 1.5817),
        (-167.594, 4.497, None),
        (-51.661, 2.782, 1.84666),
        (803.904, d9, None),
        (56.949, 2.0, 1.7552),  # 10
        (44.514, d11, None),  # 11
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
