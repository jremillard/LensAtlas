"""Zoom lens, 5 elements, 6.2 to 17.5 mm, f/3 to 5.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (12.32519, 9.05248, 0.645032),
    2: (5.88179, 11.56102, 0.64517),
    3: (0.34771, 17.64232, 0.645662),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8924, 0.00059039, 2.6928e-06, 2.5233e-07, -2.8542e-09),
    6: (68.7065, 0.0022355, -3.1159e-05, 1e-14, 1e-16),
    10: (1.709, 0.00040791, 4.5789e-05, 7.9221e-06, 1e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (34.0066, 1.0, 1.85135),  # 1
        (4.6337, 1.5818, None),
        (7.2587, 1.6, 1.84666),
        (15.2731, d4, None),
        (4.8102, 1.9, 1.6935),  # 5
        (-50.9451, 0.5, None),
        (829.9079, 0.8, 1.84666),
        (5.3589, 0.45, None),
        (-31.7966, 1.0, 1.73077),
        (-6.327, d10, None),  # 10
        (0.0, 0.6, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.5168),
        (0.0, d14, None),  # 14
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
