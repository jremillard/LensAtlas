"""Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 658.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-30.30736, 3.75768e-05, -9.389944e-08, 1.629011e-10, -9.699929e-14, -1.906152e-17, 6.719206e-20),
    2: (87.6773, 3.57514e-05, -1.198186e-07, 2.42849e-10, -1.843526e-13, -4.851966e-19, 3.878404e-20),
    17: (-98.28087, 1.742825e-05, -2.08411e-07, -5.683136e-10, 3.344891e-12, -7.390991e-15, 1.576511e-17),
    18: (-100.0, 2.003811e-05, -1.287568e-07, -8.585787e-10, 4.203414e-12, -7.788488e-15, 1.241846e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6198.378, 2.630708, 1.489992),  # 1
    (7925.966, 0.3171195, None),
    (39.00887, 1.500182, 1.816),
    (19.38906, 10.63401, None),
    (5126.807, 4.541206, 1.651597),  # 5
    (33.02215, 7.186782, None),
    (192.5698, 13.00034, 1.788001),
    (738.5878, 22.37514, None),
    (34.68041, 2.526525, 1.846659),
    (-2342.251, 2.113203, None),  # 10
    (0.0, 15.71381, None),
    (-25.94778, 1.5, 1.922864),
    (23.27625, 7.043356, 1.8155),
    (-52.54686, 3.637059, None),
    (43.10476, 5.674874, 1.804),  # 15
    (-44.91299, 0.2495246, None),
    (87.18978, 1.495283, 1.489992),
    (-2724.36, 5.0, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.578671, None),  # 22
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
