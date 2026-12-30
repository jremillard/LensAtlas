"""US6008884A, example 5: lens for printing chips with ultraviolet light, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (1.188206, 6.16724e-09, -2.61943e-13, 1.17836e-17, -2.76255e-21, 4.21652e-25, -5.26812e-29, 4.15909e-33),
    16: (-1.301521, -4.65204e-10, -6.29003e-13, -1.6626e-17, 1.21986e-21, 0.0, 0.0, 0.0),
    30: (-0.350261, -1.49448e-10, 9.99815e-15, 6.78281e-19, -6.19666e-23, 1.52611e-27, 0.0, 0.0),
    34: (0.14529, -6.72935e-09, -6.38504e-13, -3.69923e-17, 3.82079e-22, 0.0, 0.0, 0.0),
    39: (2.321086, -1.16397e-09, 1.07347e-14, -1.24164e-18, 1.19458e-22, -1.85166e-27, -1.63469e-31, 5.19016e-36),
    56: (-0.669816, -5.31655e-10, 3.31972e-14, -4.71706e-18, 3.47702e-22, -1.01574e-26, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-468.07699, 18.0, 1.50839),  # 1
    (250.12651, 3.380259, None),
    (300.99856, 25.794382, 1.50839),
    (-362.12163, 0.5, None),
    (400.86991, 22.811466, 1.50839),  # 5
    (-450.23466, 0.5, None),
    (268.972, 22.038806, 1.50839),
    (-1313.26659, 0.5, None),
    (197.05591, 29.172376, 1.50839),
    (124.31498, 17.663331, None),  # 10
    (407.81022, 13.0, 1.50839),
    (161.89912, 19.175412, None),
    (-566.17721, 13.0, 1.50839),
    (197.3762, 21.758555, None),
    (-263.68269, 13.0, 1.50839),  # 15
    (429.32073, 31.288348, None),
    (-131.12939, 13.039244, 1.50839),
    (-917.99488, 12.43712, None),
    (-413.92024, 25.461495, 1.50839),
    (-189.63472, 1.144736, None),  # 20
    (-1419.86877, 33.734236, 1.50839),
    (-253.10206, 0.5, None),
    (-17379.50305, 39.118922, 1.50839),
    (-300.0, 0.5, None),
    (585.23935, 39.230416, 1.50839),  # 25
    (-622.70279, 0.5, None),
    (352.49897, 38.565268, 1.50839),
    (-2181.80512, 2.424434, None),
    (208.28348, 35.119714, 1.50839),
    (683.31272, 18.431385, None),  # 30
    (1260.29479, 14.211733, 1.50839),
    (150.00119, 32.620701, None),
    (-2376.89219, 13.177083, 1.50839),
    (154.81553, 45.778399, None),
    (-157.58025, 13.177083, 1.50839),  # 35
    (-865.39866, 27.070384, None),
    (-153.61567, 20.81965, 1.50839),
    (-64924.10051, 16.788651, None),
    (-712.18966, 25.875, 1.50839),
    (-206.41949, 2.097883, None),  # 40
    (0.0, 12.65, None),
    (3973.02616, 41.592649, 1.50839),
    (-299.72179, 0.5, None),
    (447.61811, 49.37387, 1.50839),
    (-450.53837, 19.003149, None),  # 45
    (-279.78056, 21.961806, 1.50839),
    (-404.06473, 6.780768, None),
    (379.72454, 33.386064, 1.50839),
    (2500.0, 4.14246, None),
    (283.16075, 35.076227, 1.50839),  # 50
    (1489.01547, 0.5, None),
    (164.8865, 35.591626, 1.50839),
    (339.88457, 0.5, None),
    (144.51257, 30.264029, 1.50839),
    (294.74328, 9.221153, None),  # 55
    (550.0, 13.0, 1.50839),
    (92.59167, 25.876306, None),
    (90.49578, 63.008413, 1.50839),
    (487.58159, 14.165006, None),  # 59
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
