"""Zoom lens, 7 elements, 21.7 to 61.3 mm, f/5.1 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14
    1: (4.67, 7.19, 4.14415),
    2: (3.44, 0.88, 38.12153),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.41034, -5.51482e-05, 1.91063e-06, 1.68526e-08, -1.19361e-10),
    4: (0.39966, -3.89777e-05, 2.82415e-06, 2.17639e-09, 9.10041e-10),
    8: (3.86023, 0.000181501, 3.44959e-06, -5.71433e-08, -9.89506e-11),
    9: (2.63039, 0.000680936, -5.65432e-07, -4.2517e-08, 1.3441e-09),
    10: (7.30717, 0.000492557, -3.06237e-06, -1.20873e-08, 7.5423e-10),
    13: (-0.21906, -4.43607e-05, -2.45463e-06, 3.25195e-08, -5.34292e-10),
}  # fmt: skip


def rows(d4, d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-11.765, 1.47, 1.84665),  # 1
        (-17.013, 0.1, None),
        (27.47, 2.37, 1.60222),
        (87.421, d4, None),
        (29.52, 1.79, 1.74186),  # 5
        (77.793, 0.1, None),
        (25.48, 2.59, 1.49577),
        (-16.354, d8, None),
        (-14.468, 1.45, 1.49023),
        (-22.12, 0.1, None),  # 10
        (-265.009, 1.6, 1.80518),
        (-41.395, 3.34, None),
        (-8.833, 1.07, 1.8155),
        (-59.695, d14, None),  # 14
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
print(json.dumps(out))
