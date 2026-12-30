"""Color corrected projection lens for flight simulators, 106 mm, F/0.99, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d20
    1: (3876.02, 29.3, 2.52),
    2: (3264.13, 30.3, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.5357e-07, -1.147e-11, 5.4733e-16, 1.808e-20, -2.4692e-24, 7.0415e-29),
    2: (4.0, 1.0916e-07, -9.1896e-12, -4.4716e-16, 7.339e-20, 4.1308e-24, -6.1243e-28),
    5: (-25.0, -5.5549e-08, -2.0289e-11, 1.1519e-15, 2.4383e-19, -1.9504e-23, 1.3099e-27),
    6: (0.0, 6.95e-08, -1.1849e-11, 1.1142e-15, 1.066e-19, -3.1801e-24, -3.9466e-28),
    17: (0.0, -8.0884e-08, -1.2768e-11, -5.591e-16, -1.8983e-20, 4.4793e-24, 5.0401e-28),
    18: (-6.1068, -5.2904e-08, -1.2418e-11, -9.2265e-16, 6.0394e-20, 5.7518e-24, -9.2069e-29),
    19: (0.0, 7.6271e-08, 4.458e-11, -3.4805e-14, 9.6328e-18, -1.1505e-21, 5.2675e-26),
}  # fmt: skip


def rows(d9, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (2901.186, 15.0, 1.49354),  # 1
        (209.1157, 60.46, None),
        (-296.4704, 13.0, 1.48914),
        (296.4704, 10.0, None),
        (392.6675, 16.0, 1.49354),  # 5
        (540.9802, 67.72, None),
        (0.0, 1.91, None),
        (3148.5892, 41.0, 1.64129),
        (-189.1711, d9, None),
        (287.1786, 42.5, 1.64129),  # 10
        (-473.3888, 0.39, None),
        (233.4301, 44.0, 1.59142),
        (-400.1245, 0.05, None),
        (-398.702, 9.0, 1.81272),
        (135.889, 53.87, 1.51872),  # 15
        (-287.2871, 11.2, None),
        (-408.5138, 17.5, 1.49354),
        (-233.0149, 64.47, None),
        (-119.5886, 6.79, 1.49354),
        (-29999.9997, d20, None),  # 20
        (0.0, 7.0, 1.57487),
        (0.0, 4.3, 1.42),
        (0.0, 7.0, 1.539),
        (0.0, 0.0, None),  # 24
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
print(json.dumps(out))
