"""Zoom projection lens, 4 elements, 21.1343 to 23.0025 mm, f/2.64 to 2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8
    1: (29.91543, 25.432),
    2: (27.527784, 26.074),
    3: (25.723793, 26.602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.20743, -7.25e-05, -2.38e-07, 2.51e-09, -5.24e-12, -1.97e-14, 1.13e-16, -1.53e-19),
    2: (-0.75808, -0.00018, -7.23e-07, 4.68e-09, 4.5e-11, -8.74e-13, 4.77e-15, -9.42e-18),
    7: (-16.211, 0.000109, -3.25e-08, 5.79e-08, -1.16e-09, 1.08e-11, 0.0, 0.0),
    8: (-5.26565, -0.00014, 2.42e-06, -7.46e-11, 1.44e-12, 4.69e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (13.85, 4.87, 1.52467),  # 1
        (7.46, d2, None),
        (19.74, 4.0, 1.772499),
        (0.0, 10.38, None),
        (-12.26, 0.6, 1.846659),  # 5
        (64.27, 0.24, None),
        (28.0, 6.05, 1.80191),
        (-14.25, d8, None),  # 8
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
