"""Zoom lens of a digital camera with a field lens, f = 6.48 to 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d13
    1: (17.7824, 14.4697),
    2: (7.2911, 19.9486),
    3: (2.7346, 26.5739),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000886, 1.2326e-05, 1.1968e-06, -4.4145e-08),
    4: (0.0, 0.000724, 2.054e-05, 0.0, 0.0),
    5: (0.0, -2.0255e-05, 3.746e-05, 3.0624e-07, -1.229e-08),
    6: (0.0, -0.000693, 2.2323e-05, 9.3019e-07, -6.3603e-08),
    8: (0.0, 0.000381, 6.6355e-05, -8.865e-07, 5.2665e-07),
    9: (0.0, 0.002213, 0.000183, -1.2291e-05, 9.4402e-07),
    10: (-1.0, 0.006257, -0.000323, -7.683e-07, 3.5456e-07),
    11: (0.0, 0.005164, -0.000357, 5.986e-06, 2.5789e-07),
    14: (0.0, -0.000679, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (20.718375, 0.9, 1.622861),  # 1
        (5.180316, 2.128085, None),
        (25.02212, 1.698906, 1.590088),
        (-14.881818, 0.745285, None),
        (-8.047344, 0.75, 1.492067),  # 5
        (-90.777547, d6, None),
        (0.0, 0.099049, None),
        (7.269058, 1.625025, 1.492067),
        (-13.149202, 1.055737, None),
        (-6.482657, 0.903827, 1.590088),  # 10
        (55.611723, 0.310774, None),
        (338.084521, 2.001306, 1.489142),
        (-6.426239, d13, None),
        (34.305559, 3.0, 1.492067),
        (0.0, -0.003250332, None),  # 15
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
