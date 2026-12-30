"""Projection lens, 6 elements, 97.38 to 197.32 mm, f/2.8 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (110.86, 64.47),
    2: (23.27, 152.01),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (44.26008, 3.75484e-06, 1.20343e-06, -2.24293e-08, -3.63794e-11, 8.36121e-12, -1.61544e-13, 1.38167e-15, -4.57422e-18),
    2: (-1.19411, -7.14084e-06, 2.89317e-06, -7.72677e-08, 9.54519e-10, 9.51291e-12, -4.77554e-13, 5.71432e-15, -2.43865e-17),
    9: (-12.96262, 0.0, 3.13464e-06, 0.0, -4.68546e-09, 0.0, 1.44703e-12, 0.0, -2.95463e-16),
    10: (-4.68709, 0.0, 1.90194e-06, 0.0, -1.83504e-09, 0.0, -4.66091e-13, 0.0, 4.44571e-16),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-11399.69, 20.24, 1.80417),  # 1
        (85.99, 33.99, None),
        (104.97, 35.78, 1.92207),
        (146.05, d4, None),
        (0.0, -8.1, None),  # 5
        (78.7, 70.03, 1.75455),
        (-78.7, 11.74, 1.80441),
        (287.4, 7.61, None),
        (72.93, 12.14, 1.51035),
        (71.99, d10, None),  # 10
        (310.31, 32.38, 1.84555),
        (-1556.78, 20.0, None),
        (0.0, 10.12, 1.5168),
        (0.0, 13.95, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
