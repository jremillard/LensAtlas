"""Zoom lens, 7 elements, 5 to 20 mm, f/2.6 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (16.46, 4.43, 2.42, 0.5876),
    2: (6.98, 10.28, 2.08, 0.589728),
    3: (1.93, 21.75, 1.4, 0.59484),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012427, 4.7297e-05, -5.9826e-07, 0.0),
    4: (-1.0, -0.0013841, 5.1363e-05, -8.0877e-07, 1.2108e-09),
    7: (-1.0, 3.3563e-05, 1.044e-05, -1.8565e-06, 0.0),
    8: (-1.0, 9.5556e-05, 8.9799e-06, -2.1914e-06, 0.0),
    12: (-1.0, -0.00011761, 5.3847e-05, -1.9107e-06, 3.9014e-08),
    13: (-1.0, 0.00026787, 2.0924e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (47.746, 0.7, 1.83481),  # 1
        (7.228, 3.25, None),
        (122.138, 0.8, 1.52538),
        (17.567, 0.1, None),
        (20.355, 1.4, 1.92286),  # 5
        (153.831, d6, None),
        (7.612, 2.1, 1.48749),
        (-14.548, 0.1, None),
        (5.034, 1.8, 1.757),
        (-9.244, 0.9, 1.8061),  # 10
        (3.347, d11, None),
        (23.098, 2.0, 1.54358),
        (-15.713, d13, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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
