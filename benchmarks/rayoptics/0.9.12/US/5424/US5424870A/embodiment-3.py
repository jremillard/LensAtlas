"""Zoom lens, 6 elements, 39.3 to 87.3 mm, f/3.7 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (1.8, 12.455, 9.291451),
    2: (6.8, 7.669, 21.38422),
    3: (9.8, 4.0, 39.826),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.17292, -1.2518e-05, -8.8289e-08, -2.4904e-09, 0.0, 0.0),
    3: (0.8719, -3.7898e-06, -9.8504e-08, 1.1012e-10, 0.0, 0.0),
    4: (0.0, -2.63e-05, -5.9444e-08, 6.4113e-10, 0.0, 0.0),
    5: (2.0305, -4.244e-06, 2.0298e-07, -5.637e-09, 2.7e-17, 0.0),
    8: (-2.0297, -1.5153e-05, 1.3949e-07, 2.6837e-09, -1.2116e-11, -4.9386e-13),
    9: (-1.030098, -1.8018e-06, 2.201e-07, 3.5334e-09, -1.1493e-10, 5.3816e-13),
    10: (-14.709, -2.0087e-05, 4.1365e-07, -5.1571e-10, -1.6393e-11, 6.5682e-14),
    11: (-0.87314, -9.0389e-06, 1.1654e-07, 3.6328e-10, -2.1757e-12, 0.0),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (22.456, 3.1, 1.5168),  # 1
        (-225.805, 2.3, None),
        (-18.117, 2.2, 1.7569),
        (-20.147, d4, None),
        (-22.272, 3.3, 1.8335),  # 5
        (-69.648, 5.0, None),
        (47.02, 2.801, 1.56567),
        (-15.765, d8, None),
        (-17.815, 1.5, 1.6516),
        (62.355, 2.1, None),  # 10
        (-309.052, 2.0, 1.74),
        (-819.947, d12, None),  # 12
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
