"""Projection television lens with seven lenses, corrected for color, f = 93.869 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 1008.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-4.63485, 9.0648e-08, -1.3186e-09, 4.6609e-13, -5.4174e-17),
    5: (0.5645, -1.4683e-06, -1.1313e-09, 5.6525e-13, -1.0904e-16),
    10: (14.931, 1.1129e-06, 1.6663e-09, 2.1983e-13, -4.4776e-16),
    11: (-7.97487, 8.9574e-07, 1.8331e-09, 5.5398e-13, -4.9159e-16),
    12: (-2.6627, -1.2661e-06, 7.0506e-10, -7.5303e-13, 2.8693e-16),
    15: (4.58135, 2.3355e-07, -1.1824e-10, 1.4486e-14, -5.5873e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1144.057, 3.0, 1.6242),  # 1
    (200.0, 13.0, 1.6229),
    (-870.202, 2.0, None),
    (71.254, 8.6151, 1.4934),
    (65.501, 26.387, None),  # 5
    (97.203, 28.0, 1.6229),
    (-65.0, 2.4, 1.7472),
    (-108.879, 8.0, None),
    (0.0, 24.006, None),
    (-185.615, 7.35, 1.4934),  # 10
    (-95.741, 26.0, None),
    (-44.698, 3.67, 1.4934),
    (-70.0, 10.9, 1.4446),
    (0.0, 13.4, 1.5399),
    (-341.28, 0.0, None),  # 15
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
