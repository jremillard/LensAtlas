"""Lithography lens for 193 nm, NA 0.65, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 21
EPD = 1.0  # no value depends on it
DISTANCE = 105.794  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 2.578734e-08, 4.745639e-13, 6.50068e-17, -1.678018e-20, 4.279562e-24, -5.17601e-28, 2.484636e-32),
    6: (0.0, -9.012676e-09, -4.358875e-12, -5.57757e-17, -3.179812e-19, 1.580398e-22, -3.918078e-26, 3.088655e-30),
    10: (0.0, -5.919258e-09, 2.008735e-13, -6.096359e-18, 1.940507e-23, 1.047034e-26, -7.575362e-31, 4.928976e-35),
    18: (0.0, 2.35192e-08, -4.671977e-12, -4.175338e-16, 2.375526e-20, -2.516616e-23, 3.803074e-27, -3.735821e-31),
    23: (0.0, 1.493638e-08, 3.57029e-14, 9.485448e-18, -1.321261e-22, 1.677141e-26, -8.093104e-31, -2.980126e-36),
    26: (0.0, -9.318603e-09, -1.123034e-12, 1.185523e-17, -8.210662e-22, 3.624204e-26, -1.39816e-30, 1.728304e-35),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 17.882, 1.5602),  # 1
    (-250.133, 1.0, None),
    (235.685, 22.006, 1.5602),
    (INF, 68.311, None),
    (INF, 10.923, 1.5602),  # 5
    (120.0, 27.407, None),
    (-111.992, 10.923, 1.5602),
    (191.182, 70.036, None),
    (INF, 35.22, 1.5602),
    (-224.08, 1.0, None),  # 10
    (1399.483, 39.072, 1.5602),
    (-280.0, 1.0, None),
    (516.986, 37.25, 1.5602),
    (-450.0, 1.0, None),
    (147.904, 33.785, 1.5602),  # 15
    (360.855, 41.649, None),
    (INF, 10.923, 1.5602),
    (105.311, 37.856, None),
    (-169.528, 10.923, 1.5602),
    (149.323, 65.245, None),  # 20
    (INF, 23.307, None),
    (INF, 29.615, 1.5602),
    (-238.014, 1.0, None),
    (313.704, 47.368, 1.5602),
    (-499.327, 65.792, None),  # 25
    (288.517, 27.03, 1.5602),
    (INF, 4.645, None),
    (267.902, 38.643, 1.5602),
    (-681.522, 1.0, None),
    (128.019, 33.307, 1.5602),  # 30
    (155.605, 79.088, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6459534B1/example-5")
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
