"""Long projection lens for a liquid crystal or mirror panel, 515 mm, F/5.28, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d8, d9
    1: (17820.4, 84.377, -69.197, 340.005),
    2: (5803.75, 87.132, -33.674, 340.005),
    3: (10954.5, 85.161, -58.998, 340.005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.1941e-08, 1.1394e-12, -9.4992e-16, -5.696e-20, 1.1729e-24, -5.2932e-28),
    2: (0.0, -1.1391e-07, 1.33e-11, -3.3639e-15, 4.442e-19, -3.2536e-23, 1.2845e-27),
    4: (0.0, 5.6668e-08, -5.2761e-12, 3.704e-16, -5.8822e-20, -7.7815e-24, 2.6646e-28),
}  # fmt: skip


def rows(d4, d8, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (145.6603, 20.0, 1.49354),  # 1
        (771.1563, 8.16629, None),
        (-343.2301, 10.0, 1.59495),
        (529.631, d4, None),
        (243.9732, 20.0, 1.51872),  # 5
        (-243.9732, 97.41089, None),
        (-105.3823, 5.5, 1.59142),
        (-366.2086, d8, None),
        (0.0, d9, None),  # 9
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
