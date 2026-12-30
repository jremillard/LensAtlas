"""Zoom lens, 10 elements, 5.09 to 43.95 mm, f/3.4 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d15, d19
    1: (0.7, 16.19, 3.53, 4.908429),
    2: (8.82, 7.42, 12.57, 3.553618),
    3: (17.15, 0.6, 19.5, 3.988122),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000681929, 3.70491e-05, -6.86996e-07, 4.56364e-09),
    6: (0.0, -0.000791477, 2.05546e-05, 5.63766e-07, 1.45385e-08),
    9: (0.0, -0.000253924, 6.21051e-06, -4.27833e-07, -5.16492e-12),
    11: (0.0, -0.000773664, -8.31301e-07, -4.22688e-07, -1.20445e-07),
    12: (0.0, -9.77378e-09, 8.78024e-10, -9.31488e-07, -7.08165e-08),
    16: (0.0, -0.000246628, 1.04257e-05, -4.43353e-07, 6.07058e-09),
}  # fmt: skip


def rows(d4, d9, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.111, 0.8, 1.92286),  # 1
        (16.98, 0.3, None),
        (18.653, 3.25, 1.7725),
        (-1327927.221, d4, None),
        (-69.365, 0.8, 1.883),  # 5
        (6.396, 2.89, None),
        (-178.996, 1.66, 1.94595),
        (-16.889, 0.7, 1.883),
        (-46.559, d9, None),
        (0.0, 0.1, None),  # 10
        (6.275, 2.58, 1.58913),
        (-15.213, 0.1, None),
        (5.541, 1.69, 1.603),
        (12.437, 0.44, 2.0033),
        (3.749, d15, None),  # 15
        (27.569, 2.54, 1.7433),
        (-11.835, 0.2, None),
        (-27.715, 0.6, 1.92286),
        (37777.911, d19, None),  # 19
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
