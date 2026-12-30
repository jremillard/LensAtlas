"""Projection lens with small lateral color for a small panel, 18.3 mm, F/2.4, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 10
EPD = 0.92  # no value depends on it
DISTANCE = 875.778  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.372e-06, -4.1636e-09, -3.3306e-12, 1.6221e-14, -1.6955e-17, 5.7242e-21),
    2: (-0.71726, 1.1106e-05, 1.7218e-08, -1.4102e-11, -1.4782e-13, 1.0253e-15, -9.916e-19),
    3: (0.0, 4.5674e-06, 1.5449e-10, -3.527e-13, -1.5663e-14, 4.6591e-18, 4.283e-20),
    4: (0.0, -8.5546e-06, -1.5848e-08, -1.321e-10, -4.2174e-14, 5.4509e-16, -2.042e-18),
    18: (-64.6, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 1.2888e-06, 1.3113e-08, -3.9578e-11, 9.0021e-14, -1.056e-16, 5.2799e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (55.0, 6.0, 1.49174),  # 1
    (17.7228, 16.70218, None),
    (80.5325, 5.0, 1.49174),
    (19.6134, 10.74501, None),
    (-59.7073, 2.0, 1.43875),  # 5
    (40.1547, 8.5, 1.7725),
    (-92.7858, 0.5, None),
    (36.552, 4.5, 1.834),
    (58.4439, 17.93803, None),
    (0.0, 16.16397, None),  # 10
    (-244.0248, 10.0, 1.497),
    (-18.4972, 2.0, 1.8061),
    (-69.9376, 0.5, None),
    (73.9485, 12.0, 1.497),
    (-44.0735, 0.5, None),  # 15
    (1435.0179, 6.0, 1.48749),
    (-111.9515, 0.5, None),
    (128.8048, 8.0, 1.49174),
    (-66.7794, 5.55641, None),
    (0.0, 40.0, 1.604),  # 20
    (0.0, 2.0, 1.5168),
    (0.0, 5.01034, None),  # 22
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
