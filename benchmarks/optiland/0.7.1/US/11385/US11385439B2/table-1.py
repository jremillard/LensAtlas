"""Miniature camera lens, 5 elements, 5.51 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00053, -0.02586, 0.079973, -0.16114, 0.15209, -0.02998, -0.07448, 0.064394, -0.01698),
    2: (0.0, 0.033555, 0.19017, -1.0657, 3.3949, -6.9842, 9.2096, -7.5102, 3.445, -0.67984),
    4: (0.0, -0.10594, 0.68974, -2.3494, 7.2008, -16.344, 24.87, -23.851, 13.039, -3.0975),
    5: (0.0, -0.14777, 1.1003, -3.9469, 16.203, -40.525, 50.603, -1.7194, -64.337, 49.942),
    6: (0.0, 0.2336, -0.27686, 5.7202, -37.152, 139.2, -322.0, 452.05, -353.12, 118.17),
    7: (0.0, 0.3005, 0.49636, -3.8369, 22.64, -90.624, 227.06, -343.22, 285.63, -100.11),
    8: (0.0, 0.002252, 0.05399, -0.23697, 0.3915, -0.41028, 0.28488, -0.12734, 0.033435, -0.00389),
    9: (0.0, -0.00568, -0.014, -0.05621, 0.13809, -0.14142, 0.081588, -0.02826, 0.005642, -0.0005),
    10: (0.0, -0.18327, -0.09059, 0.40253, -0.36767, 0.16414, -0.03636, 0.002421, 0.000433, -6.4e-05),
    11: (0.0, -0.21777, 0.052162, 0.11949, -0.13662, 0.071713, -0.02228, 0.004194, -0.00044, 2.01e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3704, 0.9006, 1.55),  # 1
    (-7.3633, 0.019, None),
    (INF, 0.1225, None),
    (14.7518, 0.22, 1.67),
    (1.9484, 0.2977, None),  # 5
    (-6.8375, 0.22, 1.55),
    (15.1936, 1.1807, None),
    (-4.6989, 0.6255, 1.67),
    (-2.6707, 0.0886, None),
    (-3.3295, 0.32, 1.54),  # 10
    (14.698, 0.3057, None),
    (INF, 0.21, 1.52),
    (INF, 0.4396, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11385439B2/table-1")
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
