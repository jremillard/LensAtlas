"""Zoom lens, 11 elements, 6.88 to 20.13 mm, f/3.6 to 4.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d26
    1: (0.6, 6.248, 6.143, 1.5, 1.01135),
    2: (3.953, 2.894, 4.137, 3.506, 1.00211),
    3: (6.348, 0.5, 2.002, 5.641, 0.99741),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.40224e-05, 1.08789e-06, -2.74452e-08, -2.769e-09),
    6: (0.0, -4.1128e-05, 2.35427e-06, -1.02904e-07, -1.04317e-09),
    12: (0.0, -0.000102097, -9.39322e-06, 1.726e-06, -9.85871e-08),
    13: (0.0, 4.10092e-05, 4.30239e-06, -2.07652e-07, -2.29518e-10),
    15: (0.0, -0.000353645, 1.99877e-05, -2.90779e-06, 1.60608e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (24.314, 0.65, 1.92286),  # 1
        (11.46, 1.706, None),
        (0.0, 10.4, 1.84666),
        (0.0, 0.3, None),
        (13.444, 2.041, 1.76802),  # 5
        (-32.214, d6, None),
        (45.683, 0.5, 1.835),
        (6.67, 0.962, None),
        (-8.756, 0.45, 1.835),
        (8.338, 1.1, 1.92286),  # 10
        (77.391, d11, None),
        (13.396, 1.342, 1.80611),
        (-22.669, 1.0, None),
        (0.0, d14, None),
        (9.726, 2.058, 1.58313),  # 15
        (-6.016, 0.55, 1.84666),
        (-10.574, d17, None),
        (-3257.375, 0.5, 1.84666),
        (4.886, 1.2, 1.497),
        (7.983, 4.929, None),  # 20
        (12.428, 1.71, 1.84666),
        (-102.038, 2.2, None),
        (0.0, 1.7, 1.5168),
        (0.0, 1.12, None),
        (0.0, 0.5, 1.5168),  # 25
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
