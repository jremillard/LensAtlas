"""Projection television lens without diffractive surface, for comparison, F/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8
    1: (671.98, 27.305),
    2: (770.12, 26.612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.3461e-07, -5.673e-10, -4.5333e-13, -4.3712e-16, 4.7297e-19, -1.0474e-22),
    2: (0.0, 4.0601e-07, -2.8649e-10, 2.6176e-14, -1.3875e-15, 1.2042e-18, -2.3346e-22),
    7: (0.0, 6.6165e-07, 9.2944e-10, 3.2892e-12, -3.1069e-15, 1.2133e-18, -1.0162e-23),
    8: (0.0, 1.8506e-06, 2.9676e-09, -6.7252e-12, 1.9458e-14, -1.9846e-17, 7.6258e-21),
    9: (0.0, -9.3441e-06, 3.6121e-08, -7.8947e-11, 9.0452e-14, -5.1506e-17, 1.0853e-20),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (52.8412, 9.0, 1.4938),  # 1
        (53.6487, 23.92789, None),
        (0.0, 0.0, None),
        (62.337, 18.0, 1.59142),
        (-151.5454, 8.0, None),  # 5
        (0.0, 5.7117, None),
        (1639.1639, 9.0, 1.4938),
        (-97.1935, d8, None),
        (-40.3999, 4.0, 1.4938),
        (-42.6, 9.0, 1.432),  # 10
        (0.0, 14.1, 1.562),
        (-350.0, 0.0, None),  # 12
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
