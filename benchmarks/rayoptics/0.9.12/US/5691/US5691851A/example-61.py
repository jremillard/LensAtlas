"""Zoom lens, 6 elements, 30 to 94.65 mm, f/3.27 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (5.91, 2.0, 2.39, 2.19, 14.07, 5.20788),
    2: (2.13, 8.04, 4.34, 4.78, 6.31, 20.771691),
    3: (1.51, 0.98, 1.49, 10.9, 2.57, 63.003426),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-2.125, 2.249e-05, 2.949e-08, 6.979e-10),
    3: (0.8158, -8.155e-06, 3.714e-09, 6.233e-10),
    5: (-4.506, -3.222e-06, 2.563e-07, -1.031e-08),
    8: (34.52, 0.0001358, 1.63e-07, 7.988e-08),
    10: (-16.05, -1.283e-06, -3.407e-07, 2.543e-10),
    11: (-7.763, -4.113e-05, -1.022e-08, -1.826e-09),
    12: (-1.626, 4.315e-05, -3.382e-07, 6.583e-10),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (68.48, 1.6, 1.53171),  # 1
        (26.02, d2, None),
        (22.41, 3.5, 1.603),
        (-166.95, d4, None),
        (35.84, 2.5, 1.51822),  # 5
        (23.94, d6, None),
        (0.0, 3.9, None),
        (-35.74, 2.0, 1.76182),
        (-77.77, d9, None),
        (58.7, 4.5, 1.72915),  # 10
        (-21.35, d11, None),
        (-18.13, 1.8, 1.69679),
        (155.55, d13, None),  # 13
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
