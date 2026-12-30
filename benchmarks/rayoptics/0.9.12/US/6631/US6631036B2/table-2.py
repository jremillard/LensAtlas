"""Lithography lens with two pierced mirrors for 157 nm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 26.122  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    11: (2.3650089, 4.7948994e-08, 6.6041751e-12, -7.5629783e-16, 6.8051926e-20, -2.6661299e-24, 0.0, 0.0),
    21: (0.0, 1.5095968e-07, -5.1205494e-11, -5.6104318e-15, -1.1170202e-17, 2.5180003e-21, -1.6947646e-24, 0.0),
    26: (-7.008593, -5.923208e-08, 1.8904598e-11, -4.3789688e-16, -5.2390051e-19, 1.9122782e-22, 0.0, 0.0),
    28: (-1.0459455, -4.4855501e-11, -1.1765058e-16, -1.0495271e-21, -8.6193285e-27, -2.2741678e-32, 3.345014e-38, -3.2864982e-44),
    30: (-0.90362752, 6.1937791e-11, -1.3446162e-16, -1.5090128e-21, -7.4219927e-27, -4.5359699e-32, 1.9864632e-37, -1.4499019e-42),
    32: (-13.314258, 6.0271813e-08, 2.4503002e-11, -4.1424984e-15, 3.9174543e-19, -1.088457e-26, 0.0, 0.0),
    47: (0.43766783, -2.5904883e-08, 4.6969372e-13, 7.6664691e-17, 8.5077643e-22, -1.1862454e-26, 0.0, 0.0),
    52: (14.235947, 9.7739123e-08, -6.6275588e-12, -2.5378613e-16, -1.2819617e-19, -1.1824178e-26, 0.0, 0.0),
    65: (504.94856, -2.6166776e-08, -3.0634423e-11, 3.9649847e-15, -1.7144211e-18, -1.1873901e-26, 0.0, 0.0),
    77: (-6.3257878, 4.0959435e-08, 1.7122736e-13, 9.6394486e-16, -2.8476044e-19, 7.2741688e-24, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-226.258, 4.0, 1.55841),  # 1
    (1694.91, 7.361, None),
    (-210.02, 4.023, 1.55841),
    (-4263.571, 0.75, None),
    (353.55, 30.488, 1.55841),  # 5
    (-137.865, 0.75, None),
    (116.889, 15.735, 1.55841),
    (177.655, 5.923, None),
    (118.343, 32.491, 1.55841),
    (-373.347, 2.66, None),  # 10
    (-231.515, 7.862, 1.55841),
    (88.994, 0.864, None),
    (77.637, 8.155, 1.55841),
    (81.208, 20.608, None),
    (221.89, 9.012, 1.55841),  # 15
    (163.578, 2.429, None),
    (110.213, 27.605, 1.55841),
    (-1324.253, 9.444, None),
    (97.719, 4.0, 1.55841),
    (64.603, 14.158, None),  # 20
    (684.267, 5.079, 1.55841),
    (216.155, 24.074, None),
    (-57.188, 2.0, 1.55841),
    (-92.747, 5.064, None),
    (-72.557, 2.0, 1.55841),  # 25
    (344.86, 189.734, None),
    (0.0, 189.734, None),
    (-813.737, -189.734, "mirror"),
    (0.0, -189.734, None),
    (910.975, 189.734, "mirror"),  # 30
    (0.0, 189.734, None),
    (-416.373, 2.0, 1.55841),
    (65.887, 4.948, None),
    (80.253, 2.0, 1.55841),
    (54.61, 31.217, None),  # 35
    (-84.333, 7.747, 1.55841),
    (-75.708, 0.75, None),
    (-1017.773, 27.565, 1.55841),
    (-155.591, 5.282, None),
    (-81.31, 8.228, 1.55841),  # 40
    (-68.211, 1.949, None),
    (-78.791, 6.095, 1.55841),
    (-108.111, 2.6, None),
    (-81.487, 21.352, 1.55841),
    (-143.068, 0.938, None),  # 45
    (199.62, 40.095, 1.55841),
    (-145.642, 20.0, None),
    (0.0, 44.528, None),
    (-75.128, 4.117, 1.55841),
    (-90.888, 0.971, None),  # 50
    (-632.737, 22.418, 1.55841),
    (408.536, 0.9, None),
    (147.577, 23.537, 1.55841),
    (-284.699, 1.148, None),
    (544.076, 28.648, 1.55841),  # 55
    (-917.06, 10.169, None),
    (1123.355, 15.459, 1.55841),
    (2847.866, 22.266, None),
    (-84.178, 4.0, 1.55841),
    (-351.55, 0.75, None),  # 60
    (131.866, 26.379, 1.55841),
    (-235.538, 2.325, None),
    (222.992, 31.521, 1.55841),
    (38305.126, 9.715, None),
    (-2322.734, 22.553, 1.55841),  # 65
    (1104.047, 13.909, None),
    (-81.868, 7.918, 1.55841),
    (-177.471, 8.961, None),
    (-86.806, 6.077, 1.55841),
    (-96.333, 1.537, None),  # 70
    (0.0, 0.75, None),
    (130.184, 4.81, 1.55841),
    (97.753, 2.761, None),
    (116.56, 23.022, 1.55841),
    (-270.739, 0.75, None),  # 75
    (194.68, 18.881, 1.55841),
    (-210.64, 0.75, None),
    (55.466, 43.62, 1.55841),
    (50.189, 2.182, None),
    (37.769, 13.715, 1.55841),  # 80
    (77.0, 1.188, None),
    (60.105, 8.895, 1.55841),
    (185.707, 5.644, None),  # 83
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
