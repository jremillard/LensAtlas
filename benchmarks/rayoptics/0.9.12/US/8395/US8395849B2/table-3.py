"""Camera lens, 8 elements, 40 mm, f/3.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d12
    1: (1e10, 4.5657, 1.0),
    2: (89.041, 6.3762, 17.2114),
    3: (52.485, 5.142, 35.1276),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.5509, -2.151e-05, -1.5098e-07, 7.776e-10, -5.8133e-12),
    6: (0.0, 2.8988e-05, 1.6502e-08, -4.0958e-10, 1.7684e-12),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-68.2689, 2.0, 1.58887),  # 1
        (19.3667, 6.7, None),
        (38.4885, 4.0, 1.651),
        (-400.0451, d4, None),
        (17.9793, 4.0, 1.717),  # 5
        (-21837.618, 0.23, None),
        (23.0087, 2.0, 1.69895),
        (13.1885, 5.16, None),
        (0.0, 1.5, None),
        (-66.4939, 0.8, 1.6727),  # 10
        (26.184, 4.28, 1.5168),
        (-19.6382, d12, None),
        (556.8819, 1.7, 1.53996),
        (36.3003, 0.8, None),
        (82.241, 3.0, 1.762),  # 15
        (-250.0, 39.557453, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
