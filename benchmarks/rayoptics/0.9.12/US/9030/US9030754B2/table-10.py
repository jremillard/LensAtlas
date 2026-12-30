"""Zoom lens, 17 elements, 18.5399 to 194.9318 mm, f/3.4035 to 6.7162. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d13, d24, d32
    1: (1.582, 25.1338, 9.8417, 43.2506),
    2: (24.7478, 10.4459, 2.8601, 76.7171),
    3: (47.5001, 1.8808, 1.2014, 101.2265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -2.75012e-05, 4.52637e-07, -8.42515e-09, 7.80026e-11),
    9: (0.0, -6.10468e-05, 4.76965e-07, -8.79289e-09, 7.94088e-11),
    21: (0.0, 1.29035e-05, -9.0954e-09, 1.16929e-10, -4.20437e-13),
    25: (0.0, 4.74367e-06, -4.86981e-07, -2.7049e-09, 2.45037e-12),
    26: (0.0, 4.3469e-05, -5.05282e-07, -3.68874e-09, 1.6224e-11),
}  # fmt: skip


def rows(d5, d13, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (85.6769, 1.2, 1.84666),  # 1
        (54.5491, 6.6, 1.497),
        (-744.196, 0.2, None),
        (51.0812, 4.4, 1.51742),
        (211.4159, d5, None),  # 5
        (116.4863, 1.1, 1.83481),
        (12.9553, 6.45, None),
        (-30.6216, 1.0, 1.535),
        (43.1756, 0.2, None),
        (36.8962, 4.2, 1.80518),  # 10
        (-24.1585, 0.45, None),
        (-18.9815, 0.7, 1.7725),
        (-2518.83, d13, None),
        (0.0, 0.9, None),
        (44.4322, 3.5, 1.48749),  # 15
        (-27.913, 2.0548, None),
        (24.4675, 3.2, 1.48749),
        (-72.5666, 0.6314, None),
        (-39.6143, 0.8, 1.84666),
        (-254.6992, 1.896, None),  # 20
        (-42.9576, 0.2, 1.5146),
        (-44.5492, 0.7, 1.834),
        (16.8661, 3.0, 1.80518),
        (152.9125, d24, None),
        (27.6365, 2.0, 1.535),  # 25
        (36.8612, 0.4, None),
        (33.0498, 5.4, 1.5168),
        (-23.9442, 0.2, None),
        (-123.2342, 0.8, 1.90366),
        (21.0304, 0.5096, None),  # 30
        (24.46, 4.5, 1.61293),
        (-69.095, d32, None),  # 32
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
