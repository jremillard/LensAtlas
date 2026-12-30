"""Projection television lens with a diffractive surface, F/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (672.07, 27.225),
    2: (769.94, 26.526),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.2325e-06, -7.5049e-10, -2.713e-13, -4.1105e-16, 4.4689e-19, -1.005e-22),
    2: (0.0, -2.1192e-07, 3.0589e-11, -1.9537e-13, -1.3666e-15, 1.4025e-18, -3.2263e-22),
    9: (0.0, 9.1273e-07, 1.9563e-09, 2.4017e-12, -2.9884e-15, 1.2489e-18, -1.2894e-22),
    10: (0.0, 2.3025e-06, 3.1721e-09, -6.1199e-12, 1.9111e-14, -2.0515e-17, 7.834e-21),
    11: (0.0, -9.3441e-06, 3.6121e-08, -7.8947e-11, 9.0452e-14, -5.1506e-17, 1.0853e-20),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (55.6214, 9.0, 1.4938),  # 1
        (55.9468, 22.11697, None),
        (0.0, 0.0, None),
        (63.9494, 18.0, 1.59142),
        (-134.1724, 1.0, None),  # 5
        (19996000.0, 0.005, 9999.0),
        (0.0, 6.0, 1.4938),
        (0.0, 9.48017, None),
        (-903.7057, 8.0, 1.4938),
        (-96.6566, d10, None),  # 10
        (-40.3999, 4.0, 1.4938),
        (-42.6, 9.0, 1.432),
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
