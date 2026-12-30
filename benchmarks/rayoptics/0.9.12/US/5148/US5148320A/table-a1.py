"""Projection lens for a television tube, 83.9 mm, F/1.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 543.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 878.31  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.90945, -3.04102e-07, -3.17832e-10, 2.73442e-13, -6.7055e-17),
    4: (-2.1601, 1.54008e-07, -5.91317e-11, 2.4833e-13, -1.86228e-17),
    9: (6.19867, -3.06449e-08, 4.97526e-10, 1.87036e-13, 1.46377e-16),
    10: (-2.62756, 2.12633e-09, 1.10451e-10, 3.43109e-13, 1.71775e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (226.677, 6.682, 1.591617),  # 1
    (2045.943, 0.249, None),
    (84.498, 6.724, 1.49425),
    (153.369, 14.584, None),
    (334.907, 3.842, 1.624421),  # 5
    (110.254, 8.205, None),
    (80.508, 27.774, 1.591617),
    (-111.775, 17.664, None),
    (-144.905, 6.5, 1.49425),
    (-73.094, 26.889, None),  # 10
    (-41.819, 4.5, 1.624421),
    (-45.513, 7.1, 1.401958),
    (0.0, 14.1, 1.5398),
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
