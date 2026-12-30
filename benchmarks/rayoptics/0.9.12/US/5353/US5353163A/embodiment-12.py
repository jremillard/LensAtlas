"""Zoom lens, 8 elements, 24.7 to 47 mm, f/4 to 7.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (13.6683, 5.942482),
    2: (8.0201, 18.321721),
    3: (4.5619, 32.741217),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.752e-05, -1.528e-07, 1.863e-09, -2.984e-11),
}  # fmt: skip


def rows(d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (646.314, 1.4, 1.5186),  # 1
        (14.895, 5.94, None),
        (56.368, 2.0, 1.56384),
        (-394.173, 0.45, None),
        (12.463, 3.0, 1.60717),  # 5
        (143.065, 1.5, None),
        (-20.295, 3.3, 1.79631),
        (9.059, 4.58, 1.5186),
        (-22.896, 0.2, None),
        (28.452, 2.81, 1.5186),  # 10
        (-15.372, d11, None),
        (-28.348, 2.3, 1.80384),
        (-17.74, 4.17, None),
        (-10.896, 1.3, 1.77279),
        (-102.351, d15, None),  # 15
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
