"""Small wide-angle projection lens f/2.8, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.081  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.0087, 0.11185, -0.038569, 0.0076467, 4.2051e-05, -0.00045795, 0.00011673, -1.0594e-05),
    2: (-139.7, 0.29979, -0.21847, 0.26502, -0.16168, -0.0033097, 0.048987, -0.015045),
    6: (499.8527, 0.0031837, 0.005699, -0.0030622, 0.00092828, -0.0018127, 0.0010557, -0.00011471),
    7: (-2.7015, -0.0045767, -0.00028222, 0.0025765, -0.0012275, 0.0011901, -0.00077192, 0.0001616),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.2123, 0.4774, 1.5351),  # 1
    (-3.6559, 0.51, None),
    (INF, 2.5524, 1.5168),
    (INF, 0.0513, None),
    (INF, 1.4025, None),  # 5
    (-399.9996, 1.0971, 1.5351),
    (-2.5291, 0.1267, None),
    (15.0123, 2.0931, 1.6385),
    (-4.0415, 3.1857, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568714B2/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
