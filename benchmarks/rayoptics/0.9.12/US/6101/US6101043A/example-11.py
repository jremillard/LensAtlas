"""Zoom lens, 11 elements, 5.1 to 48.7 mm, f/2.9 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d16, d22, d24
    1: (0.5, 12.284, 5.529, 1.832, 2.512154),
    2: (12.971, 4.883, 1.347, 6.013, 2.515733),
    3: (23.475, 0.5, 0.2, 7.161, 2.533372),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00041216, -3.2215e-06, 9.0023e-08, 0.0),
    7: (0.0, 0.00027744, 2.4211e-06, 1.6608e-07, 0.0),
    13: (0.0, -0.00066034, -2.1659e-05, 5.3081e-07, -1.8714e-07),
    14: (0.0, -0.00029541, -5.9954e-06, -1.2127e-06, -7.7251e-08),
    21: (0.0, -0.00032651, -2.2504e-05, -2.0624e-06, -4.4963e-07),
    22: (0.0, 0.0018461, 5.5914e-05, -1.3108e-05, -8.95e-08),
}  # fmt: skip


def rows(d5, d11, d16, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (34.217, 0.8, 1.84666),  # 1
        (24.902, 2.968, 1.4931),
        (-395.465, 0.1, None),
        (23.286, 2.048, 1.48749),
        (58.161, d5, None),  # 5
        (83.573, 0.7, 1.7725),
        (9.371, 3.909, None),
        (-7.275, 0.6, 1.7725),
        (9.509, 0.165, None),
        (10.889, 1.166, 1.84666),  # 10
        (-29.625, d11, None),
        (0.0, 0.5, None),
        (5.757, 1.862, 1.59897),
        (997.208, 0.1, None),
        (8.468, 0.5, 1.84666),  # 15
        (5.153, d16, None),
        (5.837, 1.923, 1.48749),
        (36.246, 0.1, None),
        (5.995, 0.72, 1.84778),
        (4.073, 0.5, None),  # 20
        (4.261, 2.463, 1.49926),
        (6.138, d22, None),
        (0.0, 3.4, 1.5168),
        (0.0, d24, None),  # 24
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
