"""Zoom lens, 8 elements, 36 to 102 mm, f/2.8 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d15
    1: (4.058, 2.403, 14.751, 6.999945),
    2: (16.507, 2.499, 7.246, 23.390788),
    3: (21.599, 1.577, 2.0, 51.930737),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 5.7418e-05, -6.7859e-08, -1.0151e-10, 2.9139e-11),
    12: (0.0, 2.3518e-05, 4.9365e-08, -2.9602e-10, 6.5842e-12),
}  # fmt: skip


def rows(d4, d8, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (24.8425, 1.5, 1.80518),  # 1
        (18.5265, 0.15, None),
        (17.9785, 3.2, 1.6968),
        (37.519, d4, None),
        (-22.6604, 1.4709, 1.8044),  # 5
        (20.0538, 2.2, 1.84666),
        (-497.457, 1.0, None),
        (0.0, d8, None),
        (15.7649, 2.3318, 1.80518),
        (9.3315, 6.0106, 1.617),  # 10
        (-23.6475, d11, None),
        (-21.3076, 3.0, 1.84666),
        (-15.8954, 2.0, None),
        (-12.7239, 1.4, 1.6968),
        (-643.9197, d15, None),  # 15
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
