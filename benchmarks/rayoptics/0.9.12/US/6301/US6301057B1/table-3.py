"""Long projection lens for a liquid crystal or mirror panel, 582 mm, F/5.17-5.33, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d10, d11
    1: (29725.5, 97.24, 101.191, -160.03, 503.997),
    2: (5906.22, 98.383, 101.191, -107.978, 503.995),
    3: (8930.65, 98.079, 101.191, -131.096, 503.996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.5, 5.2242e-08, 2.1791e-12, -7.1572e-16, 3.7111e-19, -7.7946e-23, 6.041e-27),
}  # fmt: skip


def rows(d2, d6, d10, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (1252.82, 14.97, 1.49354),  # 1
        (787.0785, d2, None),
        (1406.0749, 11.0, 1.69419),
        (224.1674, 9.24, None),
        (259.5466, 28.5, 1.59142),  # 5
        (-193.9218, d6, None),
        (-239.8299, 12.0, 1.64129),
        (-157.8392, 51.18, None),
        (-143.168, 8.0, 1.48914),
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
