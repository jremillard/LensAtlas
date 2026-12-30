"""Long projection lens for a liquid crystal or mirror panel, 581-583 mm, F/5.17-5.33, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d10, d11
    1: (29756.9, 89.735, 108.498, -160.0, 503.021),
    2: (5915.35, 90.505, 108.498, -108.335, 503.99),
    3: (8940.83, 90.347, 108.498, -131.356, 503.994),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.5, 6.1378e-08, 2.4418e-12, -5.506e-16, 3.2694e-19, -7.2524e-23, 5.7428e-27),
}  # fmt: skip


def rows(d2, d6, d10, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-185148.7093, 14.97, 1.49354),  # 1
        (550.2681, d2, None),
        (483.8345, 11.0, 1.59913),
        (192.2149, 4.73853, None),
        (207.6194, 33.6, 1.49845),  # 5
        (-184.7353, d6, None),
        (-274.0555, 12.0, 1.59142),
        (-160.3742, 57.42358, None),
        (-135.8544, 8.0, 1.48914),
        (3900.0001, d10, None),  # 10
        (0.0, d11, None),  # 11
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
