"""Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 45
EPD = 1.0  # no value depends on it
DISTANCE = 160.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    35: (0.0, -1.2369e-08, 1.29803e-14, -2.12874e-19, -9.43396e-23),
    47: (0.0, 1.36582e-08, 1.93143e-13, 3.06903e-18, 4.87055e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -10.0, "mirror"),  # 1
    (-1788.71639, -29.0, 1.56033),
    (419.30758, -0.0972, None),
    (-250.61403, -33.0, 1.56033),
    (-6136.00339, -138.422781, None),  # 5
    (244.13129, -27.0, 1.56033),
    (236.86664, -0.2, None),
    (-441.03076, -17.0, 1.56033),
    (-130.33902, -13.232045, None),
    (-391.22278, -19.0, 1.56033),  # 10
    (-4917.23961, -18.6, None),
    (245.26287, -17.0, 1.56033),
    (-1615.89591, -1.84345, None),
    (-241.9587, -25.0, 1.56033),
    (14452.00549, -62.163582, None),  # 15
    (145.04293, -18.0, 1.56033),
    (347.29355, -19.661891, None),
    (248.23614, 19.661891, "mirror"),
    (347.29355, 18.0, 1.56033),
    (145.04293, 62.163582, None),  # 20
    (14452.00549, 25.0, 1.56033),
    (-241.9587, 1.84345, None),
    (-1615.89591, 17.0, 1.56033),
    (245.26287, 18.6, None),
    (-4917.23957, 19.0, 1.56033),  # 25
    (-391.22278, 13.232045, None),
    (-130.33902, 17.0, 1.56033),
    (-441.03076, 0.2, None),
    (236.86664, 27.0, 1.56033),
    (244.13129, 138.422781, None),  # 30
    (-6136.00339, 33.0, 1.56033),
    (-250.61403, 0.0972, None),
    (419.30758, 29.0, 1.56033),
    (-1788.71639, 291.668555, None),
    (8637.19547, 32.0, 1.56033),  # 35
    (-278.32248, 120.501173, None),
    (-284.21267, 21.0, 1.56033),
    (380.0, 7.64033, None),
    (977.55302, 45.0, 1.56033),
    (-289.72006, 188.67429, None),  # 40
    (-782.07989, 24.0, 1.56033),
    (275.0, 2.199165, None),
    (311.81819, 56.0, 1.56033),
    (-375.13741, 11.58872, None),
    (0.0, 10.0, None),  # 45
    (196.65458, 25.0, 1.56033),
    (180.51391, 10.087193, None),
    (253.87648, 40.0, 1.56033),
    (8600.70931, 2.214198, None),
    (157.11074, 48.0, 1.56033),  # 50
    (1256.41165, 55.106219, None),
    (113.93043, 33.0, 1.56033),
    (886.99217, 8.485632, None),
    (-18818.69933, 12.0, 1.56033),
    (207.40711, 0.1, None),  # 55
    (109.31199, 45.0, 1.56033),
    (14193.19706, 6.0, None),  # 57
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
