"""Zoom lens, 16 elements, 29 to 290 mm, f/3.4 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d21, d24, d29
    1: (1.96, 27.39, 3.76, 8.71, 38.6),
    2: (26.73, 14.57, 5.24, 3.15, 69.64),
    3: (69.14, 2.25, 5.74, 1.0, 90.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.4927e-06, -1.2052e-08, 3.8422e-11, -3.6849e-14),
    19: (0.0, -8.2665e-06, -1.1692e-08, -6.0296e-11, -1.9044e-13),
    27: (0.0, -4.8064e-05, -7.7508e-08, 1.4467e-10, -1.128e-13),
}  # fmt: skip


def rows(d6, d15, d21, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (119.092, 1.8, 1.84666),  # 1
        (76.058, 0.24, None),
        (72.983, 8.04, 1.497),
        (-1587.356, 0.2, None),
        (82.558, 4.76, 1.72916),  # 5
        (202.509, d6, None),
        (73.232, 0.1, 1.527),
        (66.041, 1.0, 1.83481),
        (18.459, 7.26, None),
        (-42.694, 0.9, 1.7725),  # 10
        (68.491, 0.1, None),
        (34.917, 5.35, 1.84666),
        (-46.673, 1.27, None),
        (-27.337, 0.9, 1.816),
        (902.144, d15, None),  # 15
        (0.0, 0.7, None),
        (23.36, 5.52, 1.618),
        (-68.725, 0.6, None),
        (39.295, 4.74, 1.58913),
        (-32.131, 0.9, 1.84666),  # 20
        (134.355, d21, None),
        (-43.267, 2.47, 1.80518),
        (-20.932, 0.8, 1.804),
        (-147.841, d24, None),
        (31.242, 4.64, 1.53172),  # 25
        (-31.242, 1.7, None),
        (-48.586, 0.4, 1.527),
        (-30.146, 0.9, 1.83481),
        (85.687, d29, None),  # 29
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
