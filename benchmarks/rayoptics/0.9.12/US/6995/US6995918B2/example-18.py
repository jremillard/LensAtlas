"""Lithography lens with four mirrors on one axis for 157 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 51.375  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.270469e-08, -2.618357e-12, 4.062834e-16, -5.211535e-20, 3.766459e-24, -1.147383e-28),
    3: (0.0, 4.411046e-09, -5.444659e-13, -4.482642e-17, 1.266365e-19, -1.67644e-23, 2.20645e-27),
    5: (0.9780048, 1.163827e-08, 2.61672e-13, -9.065597e-19, 1.119604e-20, -9.52037e-25, 9.545144e-29),
    7: (0.0, 4.411046e-09, -5.444659e-13, -4.482642e-17, 1.266365e-19, -1.67644e-23, 2.20645e-27),
    8: (-1.539537, 3.7869e-09, -9.453622e-14, 3.248795e-18, -2.012056e-22, 1.042016e-26, -2.633116e-31),
    9: (0.0, -4.149266e-09, 2.307771e-15, -1.751852e-21, -1.21313e-24, 1.190683e-29, -3.996052e-35),
    11: (-3.776756, -4.342111e-10, -2.3944e-15, 5.496039e-20, -1.406823e-24, 1.831918e-29, -9.56267e-35),
    12: (0.0, -1.673853e-09, -3.28173e-12, 6.683323e-16, -8.393102e-20, 4.958336e-24, -1.328994e-28),
    14: (-3.600157, -3.076829e-08, -3.30955e-12, 6.132785e-16, -1.002042e-19, 7.328052e-24, -3.110175e-28),
    16: (0.0, -1.673853e-09, -3.28173e-12, 6.683323e-16, -8.393102e-20, 4.958336e-24, -1.328994e-28),
    19: (0.0, 1.130381e-08, 1.048332e-12, -2.689716e-16, 1.609677e-20, -7.303308e-25, 3.91587e-29),
    20: (0.0, -2.363339e-08, -1.791151e-12, -4.488565e-16, -3.302356e-20, -6.049533e-25, -2.11023e-29),
    22: (0.0, 4.460228e-09, -2.267365e-12, -2.653562e-16, 2.051402e-20, 5.955447e-23, -4.660843e-27),
    25: (0.0, 3.016193e-07, 2.151092e-11, -3.603828e-16, -2.089239e-18, 7.756637e-22, -7.997079e-27),
    26: (0.0, 2.718387e-07, 2.254954e-11, -7.855692e-16, -2.167393e-18, 7.445927e-22, -4.578951e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (294.105, 24.41, 1.56),  # 1
    (-2765.072, 417.053, None),
    (-116.294, 15.0, 1.56),
    (-2872.831, 20.722, None),
    (-186.216, -20.722, "mirror"),  # 5
    (-2872.831, -15.0, 1.56),
    (-116.294, -383.291, None),
    (-1505.962, 429.623, "mirror"),
    (444.041, 63.934, 1.56),
    (-3099.408, 334.815, None),  # 10
    (-948.436, -300.896, "mirror"),
    (-314.227, -16.435, 1.56),
    (-824.068, -7.484, None),
    (-325.089, 7.484, "mirror"),
    (-824.068, 16.435, 1.56),  # 15
    (-314.227, 301.796, None),
    (0.0, 55.267, None),
    (654.524, 17.101, 1.56),
    (-493.112, 0.1, None),
    (127.646, 36.817, 1.56),  # 20
    (9721.169, 9.587, None),
    (124.513, 19.292, 1.56),
    (107.027, 11.036, None),
    (94.369, 15.0, 1.56),
    (93.351, 9.999, None),  # 25
    (115.073, 47.374, 1.56),
    (-373.527, 37.0, None),  # 27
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
