"""Lithography lens for 157 nm with four mirrors, 4 times smaller, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 64.582058  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.91653e-07, 6.88361e-12, -1.73883e-16, 1.14644e-19),
    4: (0.0, 2.45562e-07, 9.3752e-12, -1.2138e-15, 6.19768e-20),
    11: (0.0, -3.1789e-08, -3.50349e-12, 5.49441e-16, -1.85236e-20),
    13: (0.0, 2.74807e-08, -2.8071e-12, -9.90831e-17, -7.64627e-21),
    16: (0.0, 5.0738e-08, -7.97166e-12, -6.93684e-17, 7.61192e-21),
    23: (0.0, -1.24616e-07, 2.45376e-11, -4.36363e-15, 1.65599e-19),
    26: (0.0, -6.52972e-08, 1.17653e-11, -1.07028e-15, 6.13946e-20),
    27: (0.0, -2.72313e-08, -5.17344e-12, -9.04051e-16, -6.01541e-20),
    30: (0.0, 3.03099e-07, 1.57674e-11, 1.368e-15, 2.31671e-19),
    32: (0.0, -1.61006e-07, 1.18724e-11, 7.90687e-16, 2.71051e-20),
    37: (0.0, 8.94445e-08, 7.28182e-11, -8.86021e-15, 1.08877e-18),
    41: (0.0, 6.77633e-07, -3.77321e-10, 1.03549e-13, 2.27795e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-209.99497, 24.525484, 1.56),  # 1
    (-166.93294, 2.218319, None),
    (-155.66573, 15.657738, 1.56),
    (-112.14862, 222.368536, None),
    (-137.10069, 10.6875, 1.56),  # 5
    (-297.35521, 5.164034, None),
    (-230.99151, -5.164034, "mirror"),
    (-297.35521, -10.6875, 1.56),
    (-137.10069, -202.268536, None),
    (9031.77704, 238.12007, "mirror"),  # 10
    (-476.24503, 35.519322, 1.56),
    (-183.40344, 1.0, None),
    (232.87955, 33.691524, 1.56),
    (-6107.18575, 1.0, None),
    (296.13333, 25.457233, 1.56),  # 15
    (365.41518, 301.171316, None),
    (-2848.3383, -261.483816, "mirror"),
    (165.31377, -10.6875, 1.56),
    (383.7024, -5.0, None),
    (255.80102, 5.0, "mirror"),  # 20
    (383.7024, 10.6875, 1.56),
    (165.31377, 281.483816, None),
    (896.07542, 60.560876, 1.56),
    (-133.4687, 19.157687, None),
    (-130.23246, 70.0, 1.56),  # 25
    (-151.76418, 175.887352, None),
    (132.53655, 15.0, 1.56),
    (94.29966, 25.759223, None),
    (104.80691, 17.096377, 1.56),
    (291.29374, 30.716267, None),  # 30
    (0.0, 6.113832, None),
    (-426.893, 18.954117, 1.56),
    (-107.18535, 14.684919, None),
    (152.17692, 18.992313, 1.56),
    (2173.98608, 1.0, None),  # 35
    (84.63119, 31.851802, 1.56),
    (383.82672, 1.072291, None),
    (262.82386, 15.136062, 1.56),
    (-676.46385, 1.0, None),
    (80.48028, 37.973817, 1.56),  # 40
    (-2872.34135, 6.0, None),  # 41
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
