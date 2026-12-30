"""Zoom lens, 7 elements, 36.16 to 107.97 mm, f/3.8 to 11.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (17.0, 3.920432),
    2: (8.31, 29.596183),
    3: (4.53, 63.030168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (7.5594, -0.00010371, -7.877e-07, 1.1867e-08, -2.4625e-10, 0.0),
    9: (8.3393, 6.1247e-05, 4.2495e-08, -2.4386e-10, 1.1753e-10, -7.7475e-13),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-22.77, 1.1, 1.7408),  # 1
        (-37.64, 1.1, None),
        (110.92, 2.05, 1.5254),
        (229.11, 4.0, None),
        (62.19, 0.79, 1.834),  # 5
        (27.86, 3.45, 1.5182),
        (-13.43, 1.0, None),
        (0.0, d8, None),
        (-32.02, 2.35, 1.5254),
        (-28.02, 4.28, None),  # 10
        (-26.05, 1.31, 1.5163),
        (-37.64, 3.75, None),
        (-14.5, 1.62, 1.7292),
        (-61.14, d14, None),  # 14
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
