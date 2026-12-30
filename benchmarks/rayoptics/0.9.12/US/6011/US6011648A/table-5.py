"""Zoom lens, 2 elements, 31 to 48.5 mm, f/5.9 to 9.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d4, d6
    1: (2.0, 14.324, 12.128248),
    2: (4.5, 8.572, 24.601548),
    3: (8.0, 1.0, 50.289616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (9.097, -0.00032782, -3.6928e-06, -1.6457e-07, 7.8284e-10, -1.9359e-11, 0.0, 0.0),
    4: (0.0704, -4.5534e-05, -2.6518e-06, 2.7099e-08, 1.0353e-10, -2.2597e-11, 0.0, 0.0),
    5: (1.894, 8.975e-05, -1.7712e-07, -4.2223e-08, 9.1605e-10, -1.8828e-13, -3.1908e-14, -2.8518e-16),
    6: (5.4258, 2.2461e-05, 8.4453e-07, -3.939e-08, 5.9651e-10, -3.1746e-12, 2.5005e-15, 2.1781e-17),
}  # fmt: skip


def rows(d1, d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (0.0, 0.736, None),
        (-14.496, 5.381, 1.51728),
        (-7.345, d4, None),
        (-21.277, 6.133, 1.62017),  # 5
        (-75.383, d6, None),  # 6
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
