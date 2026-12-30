"""Projection television lens, 100 mm F/1.1, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 931.697  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0012926, -2.5748e-07, 4.9598e-11, -4.3105e-14, -4.0561e-19, 3.1034e-21, -3.984e-25, -3.7078e-29),
    6: (0.0, 0.0012343, 5.3314e-07, 3.8556e-12, -5.1567e-14, -2.2347e-18, 6.3548e-21, 2.2841e-24, 2.5831e-28),
    7: (0.0, -0.012265, -5.4747e-06, 1.4821e-08, -1.6228e-11, 6.2424e-15, 1.232e-18, -1.3634e-21, 2.1455e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (119.621, 16.3, 1.491),  # 1
    (0.0, 53.7, None),
    (0.0, 5.0, 1.538),
    (0.0, 7.2, None),
    (96.436, 16.9, 1.491),  # 5
    (-80.701, 39.6, None),
    (0.0, 5.0, 1.491),
    (0.0, 16.30041, None),  # 8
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
                coefs=[*terms],  # starts with r^2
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
print(json.dumps(out))
