"""Zoom lens, 11 elements, 6.88 to 19.78 mm, f/3.6 to 4.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d26
    1: (0.6, 6.207, 7.415, 1.513, 1.01643),
    2: (4.048, 2.759, 4.719, 4.209, 1.0158),
    3: (6.307, 0.5, 2.048, 6.88, 0.99428),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000113945, 1.80324e-06, 3.87819e-08, -5.01495e-09),
    6: (0.0, -7.47724e-05, 4.83239e-06, -1.23687e-07, -1.91289e-09),
    12: (0.0, -0.00062437, -9.16356e-05, 8.95972e-06, -1.04621e-06),
    13: (0.0, -0.000267344, -5.8831e-05, 4.21433e-06, -6.97018e-07),
    15: (0.0, -0.000319893, 4.08341e-05, -6.78945e-06, 3.78621e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (29.596, 0.8, 1.92286),  # 1
        (11.833, 1.55, None),
        (0.0, 10.34, 1.84666),
        (0.0, 0.3, None),
        (13.176, 2.001, 1.76802),  # 5
        (-32.361, d6, None),
        (39.783, 0.5, 1.835),
        (7.129, 0.891, None),
        (-9.37, 0.45, 1.835),
        (6.699, 1.135, 1.92286),  # 10
        (29.165, d11, None),
        (11.505, 1.555, 1.58313),
        (-10.84, 1.0, None),
        (0.0, d14, None),
        (10.125, 1.881, 1.58313),  # 15
        (-8.255, 0.54, 1.84666),
        (-14.464, d17, None),
        (-103.537, 0.5, 1.84666),
        (4.674, 1.253, 1.48749),
        (8.681, 2.908, None),  # 20
        (11.886, 1.597, 1.84666),
        (-76.923, 2.553, None),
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
