"""Four-element projection lens for a liquid crystal panel that keeps its focus when warm, 321 mm, F/5.32-5.58, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d10
    1: (1865.18, -33.0, 460.145),
    2: (2644.93, -52.0, 460.07),
    3: (4043.14, -67.0, 460.109),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.2973e-07, -3.2066e-11, -1.6426e-15, 8.3786e-19, 1.8877e-22, -5.5531e-26),
    2: (0.0, 6.8218e-10, -2.7966e-11, -4.1719e-14, -9.0336e-19, 4.109e-21, -1.2373e-24),
    4: (-1.0, 2.7451e-07, 2.5026e-11, 2.3591e-14, -2.0105e-18, -1.7975e-22, 1.3135e-24),
    5: (0.0, 1.7168e-07, 6.8612e-11, -3.1702e-15, 6.5307e-18, 1.3851e-21, 9.1951e-25),
    6: (0.0, 1.0298e-06, -6.3761e-10, 1.0583e-13, 9.3309e-17, -5.7638e-20, 8.7325e-24),
    7: (0.0, 1.0333e-06, -5.7606e-10, -3.5169e-15, 2.4614e-16, -1.5227e-19, 3.0756e-23),
}  # fmt: skip


def rows(d9, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (605.1548, 7.78851, 1.49354),  # 1
        (70.9296, 40.85381, None),
        (0.0, 0.667, None),
        (124.7155, 26.65211, 1.49354),
        (-144.471, 56.15536, None),  # 5
        (-115.6453, 5.6222, 1.59495),
        (2804.7799, 4.65586, None),
        (-271.492, 12.0, 1.59142),
        (-82.8601, d9, None),
        (0.0, d10, None),  # 10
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
