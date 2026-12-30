"""Lithography lens for 248 nm, NA 0.8, working example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 56.947  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    18: (0.0, -2.65532e-08, -4.16828e-13, 5.01741e-18, -6.52068e-21, 7.82794e-25, -6.18178e-29),
    33: (0.861651, -7.8482e-09, 3.01423e-12, 9.70754e-17, 1.62617e-21, -2.56672e-25, 1.42087e-29),
    37: (2.804972, -8.77018e-09, -4.80478e-13, -3.02578e-18, -2.74308e-21, 2.11317e-25, -1.37915e-29),
    54: (0.0, 5.23214e-10, 1.19414e-12, -5.86228e-17, 1.24893e-21, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-295.194, 13.0, 1.50839),  # 1
    (307.09, 11.543, None),
    (2094.974, 20.585, 1.50839),
    (-308.498, 1.0, None),
    (798.586, 25.527, 1.50839),  # 5
    (-348.935, 1.0, None),
    (421.955, 28.789, 1.50839),
    (-335.489, 1.0, None),
    (281.085, 17.0, 1.50839),
    (210.236, 3.852, None),  # 10
    (248.819, 31.665, 1.50839),
    (-312.999, 1.0, None),
    (-2000.0, 12.729, 1.50839),
    (150.843, 27.217, None),
    (-203.928, 12.0, 1.50839),  # 15
    (167.173, 26.604, None),
    (-208.236, 12.5, 1.50839),
    (957.666, 24.946, None),
    (-147.06, 18.0, 1.50839),
    (-378.007, 7.483, None),  # 20
    (-258.912, 25.237, 1.50839),
    (-168.885, 1.0, None),
    (INF, 40.27, 1.50839),
    (-266.905, 1.0, None),
    (1909.0, 44.411, 1.50839),  # 25
    (-318.771, 1.0, None),
    (281.823, 48.046, 1.50839),
    (-2703.904, 1.0, None),
    (173.11, 46.118, 1.50839),
    (491.765, 23.296, None),  # 30
    (475.493, 20.366, 1.50839),
    (120.322, 46.663, None),
    (-209.981, 12.0, 1.50839),
    (197.0, 45.464, None),
    (-114.299, 12.85, 1.50839),  # 35
    (-5000.0, 11.908, None),
    (-478.278, 42.997, 1.50839),
    (-169.87, 4.26, None),
    (INF, 8.837, None),
    (683.041, 40.543, 1.50839),  # 40
    (-386.391, 0.0, None),
    (INF, 8.716, None),
    (1378.469, 47.021, 1.50839),
    (-287.893, 17.279, None),
    (-214.067, 27.25, 1.50839),  # 45
    (-277.449, 10.0, None),
    (260.145, 42.695, 1.50839),
    (1760.879, 1.0, None),
    (189.25, 38.807, 1.50839),
    (444.163, 1.0, None),  # 50
    (180.0, 27.895, 1.50839),
    (297.607, 1.0, None),
    (155.389, 32.579, 1.50839),
    (496.127, 4.141, None),
    (712.002, 27.982, 1.50839),  # 55
    (65.481, 4.652, None),
    (66.0, 59.959, 1.50839),
    (441.381, 7.678, None),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6259508B1/table-3a")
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
