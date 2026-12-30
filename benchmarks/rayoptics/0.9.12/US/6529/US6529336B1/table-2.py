"""Projection television lens with a diffractive surface, F/1.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (669.93, 27.96),
    2: (767.93, 27.243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.362e-06, -3.0451e-11, -1.6856e-12, -9.8743e-17, 6.9042e-19, -2.0047e-22),
    2: (0.0, -4.0532e-07, 5.7926e-10, -1.6747e-12, -7.2393e-16, 1.2554e-18, -2.879e-22),
    9: (0.0, 1.4074e-06, -6.4383e-10, 8.5939e-12, -8.576e-15, 5.1244e-18, -1.6711e-21),
    10: (0.0, 2.1954e-06, 4.1546e-09, -6.3741e-12, 1.7081e-14, -1.4451e-17, 4.3058e-21),
    11: (0.0, -8.8062e-06, 3.1881e-08, -7.2816e-11, 8.6836e-14, -5.1853e-17, 1.1727e-20),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (48.2124, 6.0, 1.4938),  # 1
        (48.8057, 26.68512, None),
        (62.2295, 18.0, 1.59142),
        (-170.9164, 1.0, None),
        (19996000.0, 0.005, 9999.0),  # 5
        (0.0, 6.0, 1.4938),
        (0.0, 6.6, None),
        (0.0, 3.91941, None),
        (-1279.619, 7.0, 1.4938),
        (-94.3146, d10, None),  # 10
        (-43.9745, 4.0, 1.4938),
        (-44.0, 9.0, 1.432),
        (0.0, 14.1, 1.562),
        (-350.0, 0.0, None),  # 14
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
