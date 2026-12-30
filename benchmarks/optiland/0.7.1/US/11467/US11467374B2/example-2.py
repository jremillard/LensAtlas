"""Wide-angle lens, 7 elements, 1.232 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-3.38512, -0.00856969, 0.000650484, -1.82788e-05, 2.37224e-07, 0.0, 0.0),
    4: (-1.62065, -0.0598907, 0.204501, -0.16769, 0.0680561, -0.0138447, 0.00113096),
    5: (-1.24462, -0.0203006, -0.00485181, 0.00326609, -0.00037653, -1.34352e-05, 3.038e-21),
    6: (-2.04524, -0.0144863, 0.00158581, 0.000429263, -9.99592e-05, 2.89897e-06, 3.03833e-21),
    10: (152.248, 0.0115687, -0.0180186, 0.00604657, -0.000690061, -1.53566e-05, 3.06297e-21),
    11: (-0.574019, 0.123485, -0.0814068, 0.0227592, -0.00262791, 5.60507e-05, 3.03185e-21),
    12: (-0.574019, 0.123485, -0.0814068, 0.0227592, -0.00262791, 5.60507e-05, 3.03185e-21),
    13: (-9.86338, -0.0302532, 0.0073075, -0.00101697, 7.00083e-05, -4.38237e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.755, 0.8008, 1.8042),  # 1
    (6.0193, 1.953, None),
    (1.2352, 0.8048, 1.53345),
    (0.577, 2.8316, None),
    (-3.01, 1.3, 1.65521),  # 5
    (-2.4303, 0.7254, None),
    (INF, 0.1635, None),
    (8.5595, 1.6899, 1.618),
    (-3.0016, 0.206, None),
    (-45.0858, 0.7096, 1.65521),  # 10
    (1.9966, 0.005, 1.56732),
    (1.9966, 2.753, 1.53345),
    (-2.5644, 1.3345, None),
    (INF, 0.7, 1.5168),
    (INF, 0.125, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11467374B2/example-2")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
