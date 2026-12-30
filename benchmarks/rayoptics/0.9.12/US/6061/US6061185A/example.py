"""Projection television lens, 6 lenses, for magnifications of 13 to 58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d10
    1: (1996.8, 53.472, 21.564, 48.495),
    2: (3351.5, 52.019, 22.546, 44.028),
    3: (8479.6, 50.363, 23.668, 39.444),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.71519e-07, -1.066398e-10, -1.086259e-14, 2.872017e-18),
    2: (0.0, -1.819931e-07, -1.265557e-10, 3.076731e-16, 1.973677e-18),
    9: (0.0, -7.606231e-07, -4.117777e-10, -3.939333e-14, 4.065615e-17),
    10: (0.0, -2.399303e-07, -5.268678e-10, 6.518539e-14, 1.403711e-17),
    11: (0.0, 4.958181e-07, 1.829423e-11, -4.928216e-14, 1.073369e-17),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (116.5818, 10.0, 1.491),  # 1
        (149.146, d2, None),
        (117.7128, 28.72193, 1.5891),
        (-327.9473, 1.00422, None),
        (-1952.6521, 6.50411, 1.8052),  # 5
        (133.5159, 6.73983, None),
        (87.2099, 29.87162, 1.5891),
        (-1095.439, d8, None),
        (133.4135, 10.0, 1.491),
        (130.0155, d10, None),  # 10
        (-55.1509, 4.0, 1.5067),
        (-66.47, 8.0, 1.4383),
        (0.0, 10.3, 1.5688),
        (0.0, 0.0, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
