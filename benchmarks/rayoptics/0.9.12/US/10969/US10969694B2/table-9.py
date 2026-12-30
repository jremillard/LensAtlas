"""Lithography lens for three lines of the mercury lamp, 4:1, NA 0.5, fourth example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.292595e-08, -1.473493e-12, 4.108723e-17, -1.441173e-21, 4.164514e-26),
    9: (0.0, -2.141721e-08, 2.692943e-13, -8.365763e-18, 1.430922e-22, -3.600168e-27),
    18: (0.0, -1.049492e-07, -8.703028e-13, -4.473338e-16, 4.950635e-20, -1.204934e-23),
    22: (0.0, -5.765979e-08, -7.652188e-12, 1.83763e-16, -1.2915e-19, 1.225619e-23),
    24: (0.0, 1.784279e-08, 3.143178e-12, -8.459692e-17, 1.203754e-20, -1.296525e-24),
    32: (0.0, -4.497902e-08, -1.736971e-13, 5.334598e-18, 1.280128e-22, -1.898021e-26),
    45: (0.0, 3.320915e-08, 6.082207e-13, 6.008466e-19, 2.080786e-23, -2.19788e-26),
    52: (0.0, -7.566079e-08, -4.656266e-13, 3.360246e-16, 1.977825e-20, -1.153731e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, 1.469595),  # 1
    (0.0, 31.531075, None),
    (738.826552, 9.999542, 1.469595),
    (273.842606, 43.528505, None),
    (-202.242883, 10.0, 1.60659),  # 5
    (954.772842, 3.13027, None),
    (661.016163, 49.275966, 1.498902),
    (-221.933141, 0.997567, None),
    (474.031651, 45.46052, 1.469595),
    (-306.541179, 0.998941, None),  # 10
    (273.151891, 41.045201, 1.498902),
    (-1012.396673, 0.998509, None),
    (198.609379, 74.403117, 1.498902),
    (123.668405, 32.746432, None),
    (-231.492451, 9.997845, 1.441484),  # 15
    (96.187671, 28.201624, None),
    (-454.950333, 10.0, 1.469595),
    (167.119158, 3.633424, None),
    (195.697982, 29.656069, 1.60659),
    (-240.363488, 66.300088, None),  # 20
    (-118.197952, 10.0, 1.469595),
    (244.800727, 33.098344, None),
    (-112.614434, 10.0, 1.469595),
    (2005.609172, 0.999136, None),
    (580.553387, 41.284616, 1.441484),  # 25
    (-171.346115, 0.998726, None),
    (303.00545, 48.757667, 1.441484),
    (-291.552308, 1.0, None),
    (292.015627, 51.074053, 1.441484),
    (-263.630029, 11.251456, None),  # 30
    (0.0, -10.210301, None),
    (-397.61041, 10.0, 1.469595),
    (187.614126, 6.338592, None),
    (205.256118, 60.237854, 1.441484),
    (-195.586448, 0.994698, None),  # 35
    (-218.132959, 10.0, 1.530196),
    (217.261882, 0.997367, None),
    (202.704189, 68.267975, 1.441484),
    (-183.249952, 0.995871, None),
    (-197.194868, 10.0, 1.530196),  # 40
    (523.567957, 0.995662, None),
    (191.999505, 69.896356, 1.441484),
    (-266.324916, 7.404262, None),
    (-231.208276, 10.0, 1.469595),
    (1489.700472, 0.997633, None),  # 45
    (209.259994, 50.993042, 1.441484),
    (-635.886085, 19.3592, None),
    (131.761543, 48.839873, 1.441484),
    (-2458.82177, 8.408337, None),
    (-598.449726, 20.001881, 1.60659),  # 50
    (810.387978, 20.174918, None),
    (392.526819, 10.0, 1.469595),
    (78.3543, 2.147416, None),
    (78.127753, 36.225639, 1.569035),
    (-270.398391, 2.714763, None),  # 55
    (-216.462908, 30.444902, 1.469595),
    (311.561755, 5.685139, None),
    (0.0, 5.0, 1.469595),
    (0.0, 12.000001, None),  # 59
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
