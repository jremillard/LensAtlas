"""Zoom lens, 15 elements, 5.59 to 7.88 mm, f/2.77 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 486.1  # nm
STOP = 14
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d6, d10, d22, d27
    1: (22.04, 9.2, 6.87, 4.02, 11.650901),
    2: (6.36, 10.83, 3.17, 4.16, 12.223453),
    3: (1.0, 11.37, 1.0, 3.4, 12.687395),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.16945e-06, -2.92242e-09, 1.08638e-12, -3.77831e-17),
    6: (0.0, 3.94747e-05, 7.77268e-08, -4.35018e-09, 4.38569e-11),
    7: (0.0, -6.44646e-05, 1.20102e-07, 5.61532e-10, -1.25473e-11),
    8: (0.0, -0.000135635, -7.827e-08, 3.79122e-10, -2.98096e-12),
    27: (0.0, 4.77288e-06, -6.05949e-09, -1.35874e-10, -2.79501e-13),
}  # fmt: skip


def rows(d4, d6, d10, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (99.932, 4.0, 1.76385),  # 1
        (40.0, 18.84, None),
        (144.974, 3.35, 1.59522),
        (35.732, d4, None),
        (33.765, 1.9, 1.59522),  # 5
        (11.603, d6, None),
        (-68.622, 1.0, 1.59522),
        (17.187, 2.63, None),
        (39.671, 6.27, 1.85478),
        (-47.71, d10, None),  # 10
        (31.182, 3.02, 1.56122),
        (-15.079, 2.0, 1.80886),
        (-53.124, 3.89, None),
        (0.0, 1.0, None),
        (21.586, 1.65, 1.59522),  # 15
        (-259.436, 1.26, None),
        (-1918.264, 1.23, 1.497),
        (-50.078, 1.1, 1.6134),
        (18.998, 1.56, None),
        (30.256, 1.0, 1.85478),  # 20
        (15.648, 4.95, 1.43875),
        (-36.503, d22, None),
        (35.182, 1.5, 1.85478),
        (20.448, 7.53, 1.59522),
        (-40.003, 0.15, None),  # 25
        (20.56, 5.7, 1.804),
        (26.12, d27, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
