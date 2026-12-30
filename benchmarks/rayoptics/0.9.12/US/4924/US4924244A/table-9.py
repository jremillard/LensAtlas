"""Projection television lens with seven lenses, corrected for color, f = 92.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 996.2  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-7.57444, -4.9671e-07, -1.1978e-09, 5.5781e-13, -7.6181e-17),
    5: (1.1974, -1.3373e-06, -8.7742e-10, 5.8827e-13, -9.1165e-17),
    10: (-39658.1, -1.1723e-06, -4.283e-10, -1.6972e-13, 7.2669e-18),
    11: (53.7054, -5.578e-07, 3.1248e-10, -3.6271e-13, 1.5937e-16),
    12: (-1.06867, -1.086e-06, 1.0983e-09, -5.9134e-13, 1.3166e-16),
    15: (4.58135, 2.3355e-07, -1.1824e-10, 1.4486e-14, -5.5873e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (753.724, 3.0, 1.6242),  # 1
    (200.0, 15.0, 1.6229),
    (44196.7, 2.0, None),
    (98.5674, 8.6151, 1.4936),
    (106.493, 26.981, None),  # 5
    (95.0076, 26.0, 1.6229),
    (-60.0, 2.4, 1.6242),
    (-144.07, 5.0, None),
    (0.0, 34.245, None),
    (1386.84, 7.348, 1.4936),  # 10
    (-357.528, 23.557, None),
    (-43.0, 3.667, 1.4936),
    (-55.0, 2.37, 1.4578),
    (0.0, 15.5, 1.5401),
    (-1000.0, 0.0, None),  # 15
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
