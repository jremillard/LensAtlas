"""Zoom lens, 9 elements, 23.84 to 87.41 mm, f/5.7 to 9.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (3.03, 10.16, 3.801143),
    2: (11.81, 1.6, 51.45682),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0052557, -8.123454e-05, -3.028719e-07, -5.076391e-09, -3.201171e-11),
    15: (-0.2785561, 5.084662e-05, 4.788426e-07, 8.285935e-09, 5.741405e-11),
    16: (-1.5103492, 3.297583e-05, 2.533834e-08, -4.571333e-09, -1.111572e-10),
    17: (0.2373835, -2.626993e-05, -1.704253e-07, -2.004114e-09, -3.486062e-11),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (31.123, 3.23, 1.6685),  # 1
        (-72.11, 0.62, None),
        (-31.582, 1.0, 1.834),
        (70.055, 0.1, None),
        (8.418, 1.15, 1.49),  # 5
        (11.36, d6, None),
        (0.0, 1.58, None),
        (-5.925, 1.0, 1.5205),
        (-7.552, 0.1, None),
        (14.617, 2.48, 1.48749),  # 10
        (-12.575, 0.1, None),
        (-64.747, 1.0, 1.834),
        (34.265, 0.33, None),
        (143.365, 1.42, 1.80822),
        (-29.193, d15, None),  # 15
        (-10.585, 1.0, 1.49023),
        (-16.199, 0.1, None),
        (-13.745, 1.0, 1.61187),
        (183.207, d19, None),  # 19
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
