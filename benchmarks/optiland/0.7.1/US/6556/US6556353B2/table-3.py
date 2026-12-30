"""Lithography lens for 157 nm, NA 0.82, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 50.8015  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.55401e-07, 9.80748e-12, -5.91884e-16, 7.78132e-20, -5.93033e-24),
    5: (0.0, -2.46491e-08, 8.92562e-13, -2.49615e-17, 1.52447e-21, -4.75574e-26),
    16: (0.0, -2.26886e-08, -1.15109e-12, -2.48542e-17, -9.06227e-23, 6.0621e-25),
    20: (0.0, 4.34229e-08, -1.65895e-12, -1.73872e-16, -1.73641e-20, 3.77326e-24),
    25: (0.0, -1.8645e-08, 4.92544e-13, -1.10213e-17, 3.66735e-22, 8.85589e-27),
    51: (0.0, 5.59146e-08, -8.39865e-13, 7.21048e-17, -1.69616e-21, 1.32821e-25),
    53: (0.0, -4.52005e-08, 4.93162e-13, -1.09591e-15, 1.89066e-20, 3.84582e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-347.5929, 13.537, 1.5593067),  # 1
    (302.2015382058, 20.7597, None),
    (-110.0, 50.0, 1.5593067),
    (-2422.5818, 1.7471, None),
    (-2557.3485410327, 50.0, 1.5593067),  # 5
    (-207.0381, 1.0688, None),
    (2275.8968, 37.3056, 1.5593067),
    (-321.1111, 1.7501, None),
    (406.1096, 36.325, 1.5593067),
    (-1319.2733, 111.4377, None),  # 10
    (363.1627, 32.132, 1.5593067),
    (-5758.5764, 2.7021, None),
    (249.7397, 41.8375, 1.5593067),
    (607.9173, 1.1264, None),
    (163.5659, 50.0, 1.5593067),  # 15
    (148.5034564179, 16.1258, None),
    (INF, 13.0, 1.65669),
    (125.8, 28.5996, None),
    (-132.263, 50.0, 1.5593067),
    (-200.0, 1.0311, None),  # 20
    (-204.6707, 30.0, 1.65669),
    (360.1149, 26.866, None),
    (-141.2335, 50.0, 1.65669),
    (1284.6424, 1.0, None),
    (1167.0109348925, 43.1926, 1.5593067),  # 25
    (-194.508, 1.0, None),
    (2953.2036, 38.5362, 1.5593067),
    (-289.007, 1.0, None),
    (938.5634, 42.5674, 1.5593067),
    (-327.2097, 1.0, None),  # 30
    (-471.4329, 20.0, 1.65669),
    (288.9697, 4.2221, None),
    (259.9177, 32.6625, 1.5593067),
    (845.9434, 1.0, None),
    (357.3411, 53.9026, 1.5593067),  # 35
    (-361.0948, 8.2291, None),
    (-273.6992, 20.0, 1.65669),
    (518.028, 1.0, None),
    (362.2033, 45.0799, 1.5593067),
    (-584.1011, 5.0, None),  # 40
    (INF, 28.8776, None),
    (-372.1126, 20.2571, 1.65669),
    (345.993, 1.4781, None),
    (355.4385, 38.2789, 1.5593067),
    (-1275.1287, 1.0, None),  # 45
    (250.0, 41.8111, 1.5593067),
    (1545.4839, 20.7769, None),
    (189.9749, 40.0, 1.5593067),
    (517.611, 3.3286, None),
    (174.8289, 50.0, 1.5593067),  # 50
    (696.0056237254, 2.2748, None),
    (109.128, 45.4321, 1.5593067),
    (255.1554151634, 7.6757, None),
    (-2268.6099, 50.0, 1.5593067),
    (INF, 10.0487, None),  # 55
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6556353B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
