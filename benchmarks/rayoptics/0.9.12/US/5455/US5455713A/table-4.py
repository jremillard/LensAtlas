"""Projection lens for a television tube, 121.4 mm, F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (1484.644, 64.518),
    2: (1357.711, 65.355),
    3: (1236.432, 66.296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.7556e-07, -4.7815e-12, -1.5952e-14, 4.8239e-19, 3.3058e-22, -2.8535e-26),
    2: (0.0, 8.2442e-07, 6.8237e-11, -2.3892e-14, 4.6961e-19, 1.0456e-21, -1.5233e-25),
    9: (0.0, 3.9144e-08, 2.6405e-12, 5.29e-15, 1.2735e-18, 9.4991e-23, -7.6842e-26),
    11: (0.0, 9.6684e-07, -9.6024e-11, 6.7041e-15, -1.2783e-17, 3.0837e-21, -7.9844e-26),
    12: (0.0, 1.2158e-06, 7.1548e-11, -7.9963e-14, 3.3385e-17, -9.4825e-21, 1.5438e-24),
    13: (0.0, -1.1783e-06, 9.2161e-10, -3.1954e-13, 2.069e-17, 1.0862e-20, -1.8707e-24),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-169.1728, 10.0, 1.49354),  # 1
        (-501.3997, 26.21444, None),
        (207.2121, 30.3, 1.64129),
        (-138.6491, 16.65592, None),
        (-215.4754, 6.2, 1.73432),  # 5
        (129.571, 0.082, None),
        (130.2845, 31.0, 1.64129),
        (-130.2845, 0.15, None),
        (95.3243, 16.0, 1.49354),
        (162.6043, 10.61249, None),  # 10
        (-1703.271, 15.25198, 1.49354),
        (994.931, d12, None),
        (-72.6908, 5.0, 1.53111),
        (-72.0, 6.0, 1.439),
        (0.0, 11.0, 1.537),  # 15
        (0.0, 0.00407, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
