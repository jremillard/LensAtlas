"""Zoom lens, 5 elements, 5.53 to 10.54 mm, f/2.88 to 3.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (9.83, 1.82, 4.84, 1.185261),
    2: (4.97, 2.55, 6.36, 1.186539),
    3: (1.84, 2.78, 8.38, 1.186017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.76287, 0.00389876, -0.000144321, 6.17083e-06, -1.36024e-07),
    6: (-0.0831903, -0.000255814, -4.61725e-06, -4.27826e-06, -9.91627e-09),
    9: (0.0, 0.00376126, 0.000463225, -1.60906e-05, 4.86771e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (60.547, 1.2, 1.85),  # 1
        (4.069, 1.4, None),
        (7.188, 1.7, 1.805181),
        (28.487, d4, None),
        (0.0, 0.7, None),  # 5
        (4.042, 2.0, 1.7433),
        (-23.428, 0.2, None),
        (503.631, 0.9, 1.8331),
        (4.511, d9, None),
        (24.555, 1.3, 1.51633),  # 10
        (-11.385, d11, None),
        (0.0, 2.1, 1.51633),
        (0.0, d13, None),  # 13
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
