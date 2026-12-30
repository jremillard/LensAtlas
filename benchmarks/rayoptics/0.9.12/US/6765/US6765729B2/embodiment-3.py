"""Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 30
EPD = 1.0  # no value depends on it
DISTANCE = 34.921  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (0.0, 8.43e-09, 1.79e-13, 4.97e-18, -3.05e-22, 5.83e-26, -2.28e-30, -6.73e-34, 8.91e-38, -3.43e-42),
    20: (0.0, -5.28e-08, 5.01e-12, -3.19e-16, 3.55e-20, -3.52e-24, -1.17e-29, 7.01e-32, -8.69e-36, 3.43e-40),
    22: (0.0, 1.96e-08, -1.76e-12, -3.33e-17, 2.21e-20, -7.35e-24, 5.06e-28, 1.95e-31, -4.82e-35, 3.11e-39),
    31: (0.0, 3.74e-08, -4.29e-12, 5.69e-16, -5.41e-20, 2.63e-24, 1.41e-28, -4.22e-33, -2.53e-36, 1.99e-40),
    33: (0.0, -7.28e-08, 2.53e-12, -5.66e-16, 5.21e-20, -2.73e-24, -1.56e-28, 4.86e-33, 1.62e-36, -1.58e-40),
    36: (0.0, -4.71e-08, 4.18e-12, 4.85e-16, -1.11e-19, 9.25e-24, -5.4e-28, -1.21e-31, 2.84e-35, -1.6e-39),
    40: (0.0, -1.78e-07, -2.45e-11, 2.53e-16, 3.65e-19, -1.34e-22, -3.39e-27, 8.65e-30, -2.02e-33, 1.26e-37),
    44: (0.0, -2.79e-07, 2.75e-10, -9.23e-14, 2.19e-16, 2.15e-27, 2.76e-31, 2.74e-31, -7.16e-27, 1.15e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-144.147, 20.0, 1.55841),  # 1
    (-143.5689, 24.849, None),
    (-158.057, 15.0, 1.55841),
    (445.5917, 26.465, None),
    (-362291.091, 41.157, 1.55841),  # 5
    (-167.7266, 0.731, None),
    (-204.1721, 23.093, 1.55841),
    (-521.4298, 4.512, None),
    (1233.1796, 38.161, 1.55841),
    (-355.3331, 0.7, None),  # 10
    (-785.3737, 30.0, 1.55841),
    (-367.3718, 107.715, None),
    (0.0, -107.715, "mirror"),
    (-285.7912, -35.606, 1.55841),
    (-1724.253, -15.9, None),  # 15
    (-236.6968, -39.993, 1.55841),
    (-9508.9014, -20.148, None),
    (-644.5295, -15.053, 1.55841),
    (-178.8829, -32.313, None),
    (1546.3666, -14.968, 1.55841),  # 20
    (-127.6893, -32.237, None),
    (495.5614, -14.016, 1.55841),
    (-320.2759, -11.993, None),
    (0.0, -259.835, 1.55841),
    (0.0, -21.856, None),  # 25
    (451.0521, 21.856, "mirror"),
    (0.0, 129.918, 1.55841),
    (0.0, -129.918, "mirror"),
    (0.0, -2.5, None),
    (0.0, -7.158, None),  # 30
    (960.72, -18.405, 1.55841),
    (-655.2188, -1.009, None),
    (-146.1225, -33.261, 1.55841),
    (-1131.294, -13.637, None),
    (434.9503, -24.693, 1.55841),  # 35
    (593.2116, -0.7, None),
    (-167.6296, -18.0, 1.55841),
    (-132.7409, -0.7, None),
    (-84.2028, -26.09, 1.55841),
    (-474.4717, -0.7, None),  # 40
    (-131.1971, -18.013, 1.55841),
    (-190.6516, -0.701, None),
    (-98.2752, -52.926, 1.55841),
    (-28685.5352, -4.061, None),  # 44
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
