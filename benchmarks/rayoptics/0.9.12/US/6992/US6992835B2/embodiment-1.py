"""Zoom lens, 7 elements, 5.25 to 14.86 mm, f/2.85 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d17
    1: (10.681, 4.241, 1.006173),
    2: (4.29, 8.031, 1.011064),
    3: (0.5, 14.427, 0.9969564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00103034, -7.88083e-05, 6.96294e-06, -1.47155e-07),
    4: (0.0, 0.0001, -9.68635e-05, 8.15844e-06, -2.41075e-07),
    7: (0.0, -0.000917554, 6.15719e-07, -7.55999e-06, 9.12229e-07),
    8: (0.0, -3.76849e-05, 1.68281e-05, -8.68074e-06, 1.20926e-06),
    12: (0.0, -0.000901211, 0.000113451, -7.78351e-06, 1.90649e-07),
    13: (0.0, -0.000432058, 6.6645e-05, -4.44144e-06, 1.03362e-07),
}  # fmt: skip


def rows(d6, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (620.453, 0.55, 1.6968),  # 1
        (5.5, 0.847, None),
        (9.271, 1.0, 1.5247),
        (5.835, 1.0, None),
        (8.224, 1.368, 1.8061),  # 5
        (26.403, d6, None),
        (5.967, 2.248, 1.5247),
        (-14.376, 0.2, None),
        (5.554, 1.487, 1.834),
        (-15.338, 0.5, 1.78472),  # 10
        (3.183, d11, None),
        (12.692, 1.983, 1.5247),
        (-15.994, 1.1, None),
        (0.0, 0.7, 1.44524),
        (0.0, 0.6, None),  # 15
        (0.0, 0.5, 1.56883),
        (0.0, d17, None),  # 17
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
