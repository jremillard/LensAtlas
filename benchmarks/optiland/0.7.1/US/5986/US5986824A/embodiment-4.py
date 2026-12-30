"""Lithography lens for 248 nm, NA 0.73, 1/6, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 93.018166  # of the object

ROWS = [  # radius, thickness, index
    (INF, 25.188902, 1.508379),  # 1
    (-836.2144, 5.955046, None),
    (1911.64782, 25.001126, 1.508379),
    (-980.29408, 7.199076, None),
    (724.74283, 27.025048, 1.508379),  # 5
    (-425.71352, 8.253075, None),
    (1732.84484, 28.308821, 1.508379),
    (2156.38721, 6.911263, None),
    (274.57266, 27.299345, 1.508379),
    (-701.08185, 1.254086, None),  # 10
    (587.17694, 18.0, 1.508379),
    (132.14693, 29.898912, None),
    (-236.92794, 15.0, 1.508379),
    (205.60066, 36.332079, None),
    (-797.94478, 15.0, 1.508379),  # 15
    (197.43891, 35.754563, None),
    (-154.20559, 18.0, 1.508379),
    (-911.37773, 11.369718, None),
    (-280.44241, 30.654295, 1.508379),
    (-195.60995, 2.091399, None),  # 20
    (-6648.19419, 29.193838, 1.508379),
    (-322.97879, 1.286829, None),
    (1189.6153, 35.852434, 1.508379),
    (-323.97408, 1.000199, None),
    (1105.22955, 28.631753, 1.508379),  # 25
    (-514.1185, 1.000208, None),
    (268.55323, 25.000062, 1.508379),
    (696.798, 1.0, None),
    (181.99093, 39.946087, 1.508379),
    (328.60609, 5.667799, None),  # 30
    (498.23912, 20.0, 1.508379),
    (127.73538, 35.789894, None),
    (-286.1495, 15.0, 1.508379),
    (185.792, 43.739207, None),
    (-131.11685, 20.0, 1.508379),  # 35
    (-2707.70296, 14.39881, None),
    (-448.62719, 51.458042, 1.508379),
    (-199.64363, 24.725376, None),
    (INF, 10.178834, None),
    (INF, 34.031239, 1.508379),  # 40
    (-336.88921, 1.001916, None),
    (2489.28283, 27.886559, 1.508379),
    (-568.31688, 1.0, None),
    (493.91664, 25.001188, 1.508379),
    (245.83233, 8.99027, None),  # 45
    (306.42712, 55.523092, 1.508379),
    (-478.7702, 1.000066, None),
    (262.8404, 29.61841, 1.508379),
    (683.83171, 1.000021, None),
    (155.92064, 32.547455, 1.508379),  # 50
    (255.17935, 1.000249, None),
    (90.16409, 43.474484, 1.508379),
    (64.32039, 31.513226, None),
    (152.67222, 25.232236, 1.508379),
    (INF, 1.000117, None),  # 55
    (949.82698, 12.5, 1.508379),
    (57.23525, 1.000587, None),
    (51.10929, 30.702088, 1.508379),
    (3126.64885, 14.592194, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986824A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
