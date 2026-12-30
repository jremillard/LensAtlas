"""Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 50.2691  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -1.40916e-07, 5.65597e-12, -3.01261e-16, -2.07339e-20, 5.54668e-24, -5.85529e-28),
    4: (0.0, 3.195e-09, -6.16429e-13, -1.70315e-17, 4.86911e-21, -1.44218e-25, 9.26412e-30),
    6: (0.0, 2.63695e-08, 6.76253e-13, -8.28213e-18, -1.21949e-21, 5.72412e-26, -8.06708e-31),
    17: (0.0, -8.79103e-08, 9.50068e-13, 1.84679e-16, 1.97968e-20, 1.07088e-24, -1.73148e-28),
    27: (0.0, 4.01293e-09, 3.00603e-13, -3.1013e-18, 2.69304e-23, -1.08809e-28, 3.41338e-33),
    37: (0.0, -1.4122e-08, -7.60266e-12, -4.29061e-16, 1.79175e-21, 7.05845e-24, -3.21978e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-310.0151, 14.1998, 1.5603261),  # 1
    (303.6996, 31.5711, None),
    (-100.7999, 43.9802, 1.5603261),
    (-223.9596, 9.5226, None),
    (723.6127, 40.8525, 1.5603261),  # 5
    (-326.4452, 1.4173, None),
    (1771.0971, 46.9449, 1.5603261),
    (-289.4624, 104.4363, None),
    (315.8237, 54.1717, 1.5603261),
    (-982.0234, 5.9069, None),  # 10
    (177.1899, 46.2445, 1.5014548),
    (2145.8394, 52.0242, None),
    (-383.7553, 14.4116, 1.5603261),
    (103.2214, 24.7417, None),
    (-406.0024, 33.8665, 1.5603261),  # 15
    (264.303, 20.2564, None),
    (-130.6551, 36.7937, 1.5603261),
    (243.2466, 22.7571, None),
    (-214.9802, 30.3809, 1.5603261),
    (-138.6461, 1.672, None),  # 20
    (INF, 21.7611, 1.5603261),
    (-503.4971, 3.2133, None),
    (300.0, 39.0994, 1.5603261),
    (1276.4893, 64.3575, None),
    (INF, 17.6348, None),  # 25
    (634.9754, 23.4375, 1.5603261),
    (428.5036, 1.0, None),
    (374.4189, 48.215, 1.5014548),
    (-377.284, 5.8246, None),
    (312.6914, 30.9155, 1.5603261),  # 30
    (1319.1903, 24.0395, None),
    (272.3437, 35.8174, 1.5603261),
    (2421.5392, 21.5533, None),
    (111.2389, 35.3044, 1.5603261),
    (217.9576, 8.7809, None),  # 35
    (117.8762, 24.0827, 1.5603261),
    (206.3743, 8.3992, None),
    (-4906.7588, 47.4235, 1.5603261),
    (INF, 12.7196, None),  # 39
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606144B1/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
