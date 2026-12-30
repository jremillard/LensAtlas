"""Projection television lens, 8 lenses, F/1.19, f = 123.672 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1409.8  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.68971, 5.74158e-08, 5.90563e-11, 1.0864e-14, -5.93097e-18),
    4: (1.98054, 2.81909e-07, 9.24649e-11, 2.25813e-14, -7.29934e-18),
    12: (44.5645, -8.85467e-07, -3.30435e-10, 1.67375e-14, -1.14804e-17),
    13: (-12.7959, -7.28152e-07, -3.43266e-10, 3.40509e-14, -9.39072e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (109.676, 16.723, 1.59162),  # 1
    (714.714, 1.178, None),
    (135.366, 6.886, 1.49425),
    (157.101, 14.75, None),
    (871.659, 3.935, 1.62442),  # 5
    (111.14, 25.758, None),
    (96.04, 29.792, 1.59162),
    (-106.716, 3.935, 1.62443),
    (446.034, 9.322, None),
    (160.126, 16.723, 1.59162),  # 10
    (-220.675, 27.516, None),
    (-606.353, 8.263, 1.49425),
    (-224.811, 19.0, None),
    (-63.298, 3.45, 1.62443),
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
