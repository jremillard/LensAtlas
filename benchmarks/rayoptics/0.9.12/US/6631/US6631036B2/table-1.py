"""Lithography lens with two pierced mirrors for 193 nm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.38  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    21: (-1.0, -1.9848605e-11, -8.4715921e-17, -1.3387343e-22, 1.3839731e-28, 1.7162287e-33, 4.8454645e-39, -3.3053653e-45),
    23: (-1.0, 1.6864605e-11, -4.4304487e-17, -1.5039086e-22, 2.5301236e-28, -7.1050165e-36, -2.3458802e-39, 3.7124535e-44),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-152.31391, 9.367, 1.56006),  # 1
    (-934.28326, 17.0479, None),
    (-258.50662, 17.9979, 1.56006),
    (-144.13579, 1.5242, None),
    (154.21865, 34.9172, 1.56006),  # 5
    (-1044.16454, 50.7402, None),
    (-368.80081, 10.1606, 1.56006),
    (238.39923, 2.8591, None),
    (138.64466, 18.7404, 1.56006),
    (312.00878, 44.3518, None),  # 10
    (-122.26492, 12.8011, 1.56006),
    (-126.81758, 23.6934, None),
    (177.4768, 19.3377, 1.56006),
    (11788.39412, 15.9136, None),
    (-172.90112, 7.5815, 1.56006),  # 15
    (295.0257, 40.3349, None),
    (149.52872, 16.3659, 1.56006),
    (134.69462, 72.7792, None),
    (-79.93868, 10.3887, 1.56006),
    (-1129.04446, 361.0, None),  # 20
    (-981.42317, -295.0, "mirror"),
    (0.0, -215.0, None),
    (1113.03904, 500.6296, "mirror"),
    (226.6031, 8.2622, 1.56006),
    (68.17289, 114.8808, None),  # 25
    (-91.6603, 20.985, 1.56006),
    (-111.26948, 4.244, None),
    (-1008.42184, 16.6387, 1.56006),
    (-119.24333, 127.0374, None),
    (-105.29899, 8.729, 1.56006),  # 30
    (-151.29067, 0.0532, None),
    (6408.14692, 13.0429, 1.56006),
    (-304.404, 26.5391, None),
    (115.05002, 19.9112, 1.56006),
    (113.02003, 18.2856, None),  # 35
    (480.50139, 16.6611, 1.56006),
    (-425.21265, 25.4688, None),
    (-154.46333, 14.1991, 1.56006),
    (-240.64362, 8.7927, None),
    (289.04838, 24.5556, 1.56006),  # 40
    (-469.5316, 22.0894, None),
    (-127.91442, 14.2424, 1.56006),
    (-179.26273, 67.4834, None),
    (4904.05552, 29.6764, 1.56006),
    (-179.72857, 8.1164, None),  # 45
    (-152.96898, 13.7764, 1.56006),
    (-203.54702, 12.9619, None),
    (-127.62811, 14.1864, 1.56006),
    (-139.16594, 0.4118, None),
    (0.0, 8.0, 1.56006),  # 50
    (0.0, 4.0, None),
    (0.0, 0.0001, None),
    (121.70233, 15.3662, 1.56006),
    (109.92284, 36.1371, None),
    (219.24113, 30.1687, 1.56006),  # 55
    (-303.4176, 31.5237, None),
    (73.58279, 65.3446, 1.56006),
    (43.81552, 3.1551, None),
    (41.37557, 28.5961, 1.56006),
    (604.7733, 8.6625, None),  # 60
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
