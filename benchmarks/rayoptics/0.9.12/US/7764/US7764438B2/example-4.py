"""Zoom lens, 8 elements, 6.61 to 31.75 mm, f/3.41 to 4.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d15, d17
    1: (0.788, 9.864, 2.354, 4.257),
    2: (2.232, 7.392, 7.289, 3.532),
    3: (6.973, 4.459, 8.263, 4.215),
    4: (9.211, 2.556, 8.516, 4.56),
    5: (11.312, 1.5, 10.559, 2.497),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.30559e-06, -1.00105e-08, 0.0, 0.0),
    4: (0.0, 2.5674e-05, -3.85836e-08, -5.49885e-10, 1.58584e-11),
    5: (0.0, 9.26214e-05, 1.46075e-05, -5.55617e-07, 7.56943e-09),
    6: (-0.506, -0.000289325, 2.96203e-05, -7.14232e-07, 1.38028e-08),
    10: (0.173, -0.00132851, 2.46293e-05, -3.40819e-06, 7.87783e-08),
    11: (0.0, 0.000776003, 3.28829e-05, 0.0, 0.0),
    16: (2.34, 0.000121657, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (16.844, 0.8, 1.92286),  # 1
        (12.784, 0.102, None),
        (12.17, 3.35, 1.58913),
        (-80.304, d4, None),
        (-21.251, 0.8, 1.8061),  # 5
        (4.237, 1.128, None),
        (6.732, 1.8, 1.92286),
        (13.803, d8, None),
        (0.0, 0.1, None),
        (5.271, 1.9, 1.58313),  # 10
        (-12.812, 0.162, None),
        (17.207, 1.7, 1.816),
        (-5.54, 0.7, 1.6668),
        (3.652, 0.8, None),
        (0.0, d15, None),  # 15
        (16.176, 2.2, 1.58913),
        (-21.83, d17, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.59, None),  # 21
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
