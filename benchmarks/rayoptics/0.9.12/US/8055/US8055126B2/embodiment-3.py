"""Zoom lens, 14 elements, 5.9 to 38.35 mm, f/3.6 to 4.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d15, d19, d22, d24, d31
    1: (0.405, 11.634, 8.571, 0.602, 3.321, 1.994431),
    2: (7.128, 4.911, 4.278, 4.627, 3.589, 2.014172),
    3: (11.639, 0.4, 0.887, 6.475, 5.132, 2.003435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.59075e-05, -2.51774e-07, -1.49729e-09, -2.51016e-11),
    8: (0.0, -3.06037e-05, -2.1727e-07, -7.7796e-10, -1.60777e-11),
    9: (0.0, 0.000145633, -4.28229e-07, -3.29898e-07, 9.48712e-09),
    10: (0.0, 0.000100577, 9.26674e-06, -9.74615e-07, 1.87934e-08),
    16: (0.0, -8.92383e-06, 1.32511e-05, -5.23495e-07, 4.72708e-08),
    17: (0.0, 0.000165261, 1.20884e-05, -4.19449e-07, 4.72599e-08),
    20: (0.0, -8.65661e-05, 1.86235e-06, -3.39148e-08, 1.15689e-09),
}  # fmt: skip


def rows(d8, d15, d19, d22, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (43.7149, 0.6, 1.92286),  # 1
        (13.6975, 2.4, None),
        (0.0, 10.5, 2.00069),
        (0.0, 0.2, None),
        (27.3914, 2.357, 1.497),  # 5
        (-30.1302, 0.2, None),
        (22.4954, 2.136, 1.8208),
        (-141.5295, d8, None),
        (48.0, 0.65, 1.85135),
        (7.1855, 1.901, None),  # 10
        (-12.5461, 0.765, 1.83481),
        (12.8066, 1.572, 1.92286),
        (-17.5048, 0.252, None),
        (-10.3716, 0.755, 1.883),
        (-101.0233, d15, None),  # 15
        (13.6549, 1.516, 1.61881),
        (-24.0589, 0.2, None),
        (0.0, 1.5, None),
        (0.0, d19, None),
        (16.9864, 2.278, 1.58313),  # 20
        (-6.8237, 0.4, 1.8061),
        (-13.0972, d22, None),
        (24.0096, 0.4, 1.90366),
        (7.3787, d24, None),
        (10.8706, 2.574, 1.48749),  # 25
        (-10.6551, 0.4, 1.84666),
        (-14.532, 0.9, None),
        (-23.8103, 0.4, 1.8061),
        (-73.6595, 8.062, None),
        (0.0, 0.3, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
