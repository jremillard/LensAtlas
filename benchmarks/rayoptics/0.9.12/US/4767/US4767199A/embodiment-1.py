"""Projection lens for a television tube, 148.264 mm, F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1657.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.4213, -1.833e-08, 8.328e-12, -6.46e-16, 1.536e-19),
    13: (0.3146, -3.321e-08, 2.188e-12, 1.849e-15, -8.994e-20),
    14: (-0.3004, -1.432e-07, 3.929e-11, 6.206e-16, -2.109e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (170.31, 14.22, 1.6779),  # 1
    (981.29, 0.59, None),
    (93.32, 18.53, 1.6935),
    (259.13, 0.59, None),
    (275.33, 3.54, 1.54072),  # 5
    (61.51, 56.75, None),
    (-76.53, 3.95, 1.7552),
    (4872.8, 20.46, 1.6935),
    (-98.26, 0.28, None),
    (291.93, 18.39, 1.6935),  # 10
    (-215.9, 40.82, None),
    (264.48, 30.6, 1.49178),
    (-172.05, 44.1, None),
    (-80.05, 3.95, 1.49178),
    (0.0, 16.92, 1.45),  # 15
    (0.0, 11.62, 1.5),
    (-2350.0, 0.0, None),  # 17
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
print(json.dumps(out))
