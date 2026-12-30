"""Wide projection television lens, 71.8 mm, F/1.07, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 780.942  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.6255e-06, -4.9008e-10, 3.3009e-14, 5.0819e-17, 5.479e-21, 8.3799e-24),
    2: (0.0, -7.0677e-07, 2.2103e-09, -2.2134e-13, 1.9732e-16, -5.9307e-19, 1.802e-22),
    3: (0.0, 1.9964e-06, 4.9793e-10, -2.9749e-13, -3.7876e-16, -2.5536e-19, 1.5078e-22),
    4: (0.0, 9.7271e-07, -1.7446e-09, 1.1026e-13, -8.829e-17, 7.5451e-21, 4.9259e-23),
    7: (0.0, -3.2052e-06, 2.6523e-09, -2.9026e-12, -1.5554e-16, 3.2886e-19, 2.6018e-22),
    8: (0.0, -3.0346e-06, -2.131e-10, -4.5092e-13, -7.7109e-16, 2.1257e-19, 3.394e-22),
    9: (0.0, -3.5824e-07, 5.4545e-10, 3.6603e-12, -5.2265e-15, 4.1407e-18, -1.245e-21),
    10: (0.0, 8.7765e-07, 3.7964e-09, -6.071e-12, 1.0036e-14, -6.2761e-18, 1.4278e-21),
    11: (0.0, -7.1405e-06, 1.4096e-08, -2.4445e-11, 2.4265e-14, -1.2615e-17, 2.2349e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (67.3941, 9.0, 1.49354),  # 1
    (466.5153, 4.33006, None),
    (-377.8122, 6.0, 1.59495),
    (96.8284, 0.5, None),
    (102.5189, 20.0, 1.64129),  # 5
    (-102.5189, 0.5, None),
    (61.3027, 7.42, 1.49354),
    (73.0248, 11.1582, None),
    (1239.739, 10.6, 1.49354),
    (-83.0838, 25.9246, None),  # 10
    (-47.9502, 4.0, 1.49354),
    (-43.778, 9.0, 1.433),
    (0.0, 13.0, 1.566),
    (-350.0, -0.00106, None),  # 14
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
