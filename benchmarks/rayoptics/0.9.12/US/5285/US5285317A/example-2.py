"""Zoom lens, 11 elements, 6.69 to 50.47 mm, f/1.4 to 2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20, d24
    1: (1.0, 11.812, 2.466, 2.128, 0.09983067),
    2: (9.638, 6.168, 6.715, 3.523, 0.1081469),
    3: (14.35, 1.0, 14.406, 1.0, 0.1004654),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00018935, -2.3305e-07, -1.3264e-08),
    18: (0.0, -0.00013448, 1.8898e-06, -4.0886e-08),
}  # fmt: skip


def rows(d5, d10, d17, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (50.2819, 1.0, 1.84666),  # 1
        (24.5517, 5.1, 1.60311),
        (-68.8981, 0.15, None),
        (19.6834, 3.2, 1.60311),
        (55.3377, d5, None),  # 5
        (43.4657, 0.9, 1.6935),
        (7.4173, 2.0, None),
        (-8.7246, 0.8, 1.6935),
        (10.7211, 2.3, 1.84666),
        (74.0414, d10, None),  # 10
        (0.0, 1.5, None),
        (10.1707, 4.1, 1.6935),
        (-51.2962, 0.2, None),
        (14.385, 3.0, 1.744),
        (-99.3361, 0.2, None),  # 15
        (128.4664, 0.9, 1.76182),
        (6.6124, d17, None),
        (10.3061, 4.8, 1.6935),
        (-13.1378, 1.0, 1.84666),
        (-38.1228, d20, None),  # 20
        (0.0, 5.1, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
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
