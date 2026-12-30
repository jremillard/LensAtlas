"""Projection television lens, 8 lenses, F/1.19, f = 123.672 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1404.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.026212, 9.15355e-08, 5.65962e-11, 1.66129e-14, -6.40858e-18),
    4: (1.57228, 2.68149e-07, 1.0335e-10, 1.5866e-14, -6.02573e-18),
    12: (50.0, -1.39937e-06, -2.13299e-10, -5.25607e-14, 3.17716e-18),
    13: (12.089039, -9.7231e-07, -2.78515e-10, -4.74237e-15, -3.77278e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (130.856, 16.723, 1.59162),  # 1
    (1350.186, 1.178, None),
    (146.151, 6.886, 1.49425),
    (167.972, 23.744, None),
    (-473.44, 3.935, 1.62442),  # 5
    (183.152, 23.53, None),
    (99.451, 27.129, 1.59162),
    (-86.885, 3.935, 1.62443),
    (-528.18, 13.681, None),
    (155.618, 16.723, 1.59162),  # 10
    (-747.491, 32.286, None),
    (-2156.2, 8.263, 1.49425),
    (-315.759, 11.0, None),
    (-63.802, 3.64, 1.62443),
    (0.0, 14.1, 1.40196),  # 15
    (0.0, 14.5, 1.5398),
    (-550.0, 0.0, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
