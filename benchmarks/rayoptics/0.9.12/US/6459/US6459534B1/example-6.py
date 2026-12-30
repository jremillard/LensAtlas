"""Lithography lens for 193 nm, NA 0.65, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 64.4  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.46117e-08, -1.254678e-12, 1.741418e-17, -3.942618e-21, 2.970299e-27),
    8: (0.0, 1.330433e-08, 3.996524e-12, -6.42534e-16, 8.539215e-20, -1.018743e-23),
    10: (0.0, -7.314349e-08, -3.668407e-13, -6.55124e-17, -5.632962e-21, -1.001277e-24),
    15: (0.0, -8.288231e-08, 4.47004e-12, 9.953928e-16, 1.175441e-19, 4.568658e-25),
    18: (0.0, -3.010817e-09, 7.230562e-13, 1.976312e-17, 3.752192e-22, -2.789718e-26),
    25: (0.0, -2.381635e-08, 5.863091e-13, 1.88735e-17, -6.092378e-21, 2.398328e-24),
    31: (0.0, 1.189738e-09, 2.57927e-13, -9.540845e-19, 1.898098e-22, -4.477469e-27),
    40: (0.0, -5.338672e-08, 2.479306e-11, 2.425502e-15, -1.556929e-19, 7.470691e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 21.483, 1.5602),  # 1
    (-223.52, 0.7, None),
    (324.053, 19.299, 1.5602),
    (-353.7, 42.878, None),
    (-194.376, 11.0, 1.5602),  # 5
    (169.712, 9.737, None),
    (0.0, 11.0, 1.5602),
    (176.122, 49.836, None),
    (0.0, 22.771, 1.5602),
    (-185.168, 0.7, None),  # 10
    (423.634, 23.637, 1.5602),
    (-244.092, 34.286, None),
    (-219.694, 11.0, 1.5602),
    (180.011, 35.532, None),
    (-101.095, 11.0, 1.5602),  # 15
    (0.0, 36.544, None),
    (0.0, 41.224, 1.5602),
    (-165.0, 0.7, None),
    (613.031, 37.099, 1.5602),
    (-314.522, 0.7, None),  # 20
    (155.889, 46.421, 1.5602),
    (-16193.78, 37.763, None),
    (-545.453, 11.0, 1.5602),
    (123.496, 47.345, None),
    (-107.334, 11.0, 1.5602),  # 25
    (0.0, 0.7, None),
    (0.0, 22.257, None),
    (0.0, 39.601, 1.5602),
    (-369.755, 32.4, None),
    (0.0, 31.385, 1.5602),  # 30
    (-260.069, 3.099, None),
    (320.054, 35.813, 1.5602),
    (-1109.205, 0.7, None),
    (180.0, 44.852, 1.5602),
    (0.0, 0.7, None),  # 35
    (118.0, 45.269, 1.5602),
    (243.132, 13.16, None),
    (-1170.643, 16.269, 1.5602),
    (83.151, 5.965, None),
    (113.618, 41.305, 1.5602),  # 40
    (0.0, 27.47, None),  # 41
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
