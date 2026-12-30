"""Zoom lens, 9 elements, 6.28 to 16.60 mm, f/2.9 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.31  # no value depends on it

POSITIONS = {  # d7, d14, d16, d18, d22
    1: (12.6, 3.5, 1.93, 3.31, 0.619481),
    2: (6.92, 6.67, 6.79, 0.97, 0.625142),
    3: (0.5, 4.71, 14.46, 1.67, 0.651586),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00024193, -4.5186e-06, -1.4441e-08),
    8: (0.0, -5.2281e-05, 3.3736e-07, 0.0),
    9: (0.0, 0.00017982, 0.0, 0.0),
    17: (0.0, -0.00067128, 0.0, 0.0),
    18: (0.0, -0.00031484, -4.8228e-06, 3.5895e-07),
}  # fmt: skip


def rows(d7, d14, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.8, 1.8061),  # 1
        (7.332, 2.05, None),
        (0.0, 6.8, 1.84666),
        (0.0, 0.27, None),
        (18.001, 0.7, 1.77187),  # 5
        (11.055, 1.43, 1.84666),
        (28.619, d7, None),
        (8.253, 1.62, 1.58636),
        (-45.392, 1.35, None),
        (5.185, 1.41, 1.48749),  # 10
        (10.184, 0.6, 1.80518),
        (3.472, 0.22, None),
        (3.672, 1.2, 1.69305),
        (4.256, d14, None),
        (11.421, 1.27, 1.52969),  # 15
        (39.148, d16, None),
        (-250.942, 2.01, 1.6),
        (-15.309, d18, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.51, None),  # 20
        (0.0, 0.3, 1.51633),
        (0.0, d22, None),  # 22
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
