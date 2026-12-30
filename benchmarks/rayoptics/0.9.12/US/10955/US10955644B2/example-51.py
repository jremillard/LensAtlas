"""Zoom lens, 21 elements, 152.76 to 391.36 mm, f/4.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (47.19, 27.27, 37.82),
    2: (71.14, 17.39, 23.74),
    3: (84.39, 2.0, 25.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -4.43829e-07, 5.54012e-10, 7.07238e-13),
    17: (0.0, 1.10979e-06, 3.60298e-10, 1.21521e-12),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (212.744, 2.5, 1.8061),  # 1
        (105.176, 13.3, 1.43875),
        (-430.512, 0.3, None),
        (98.328, 11.0, 1.497),
        (1296.115, d5, None),  # 5
        (1294.917, 5.2, 1.90366),
        (-61.847, 1.5, 1.6968),
        (-329.996, 2.84, None),
        (-1144.889, 1.5, 1.6968),
        (32.781, 4.26, 1.90366),  # 10
        (79.252, 4.21, None),
        (299.599, 1.5, 1.83481),
        (60.291, 4.2, None),
        (-40.073, 1.5, 1.804),
        (217.512, d15, None),  # 15
        (69.46, 5.2, 1.497),
        (-104.254, 0.3, None),
        (193.223, 1.4, 1.90366),
        (60.966, 5.45, 1.497),
        (-82.319, d20, None),  # 20
        (33.173, 6.96, 1.59282),
        (188.697, 2.0, None),
        (0.0, 15.94, None),
        (160.026, 1.3, 1.92286),
        (733.373, 1.0, 1.497),  # 25
        (32.631, 1.82, None),
        (-132.411, 1.0, 1.6228),
        (50.178, 3.5, None),
        (-71.835, 1.8, 1.62299),
        (-29.423, 0.43, None),  # 30
        (36.322, 2.39, 1.62299),
        (-101.148, 0.94, None),
        (-30.113, 1.0, 1.8061),
        (80.083, 48.8, None),
        (85.101, 7.26, 1.58144),  # 35
        (-29.212, 1.5, 1.883),
        (-44.842, 27.52, None),  # 37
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
