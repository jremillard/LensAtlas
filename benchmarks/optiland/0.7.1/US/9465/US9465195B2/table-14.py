"""Camera lens, 7 elements, 29.302 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (0.0, -0.000870036789, 0.00328231387, -0.000327418321, 0.000300555114, -0.000233901433, 7.05966748e-05, -9.79502977e-06, 5.23258248e-07),
    8: (0.0, -0.00108100854, 0.00353783614, -0.000832352726, 0.000333987674, -8.59622839e-05, -1.16991267e-06, 3.51001918e-06, -3.70112053e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.1104, 0.81, 1.688931),  # 1
    (10.4998, 2.5, 1.882997),
    (316.3598, 0.25, None),
    (100.6698, 1.0, 1.897063),
    (24.8923, 2.0, None),  # 5
    (INF, 3.86, None),
    (-7.3107, 1.0, 1.568645),
    (-17.6134, 0.31, None),
    (23.8054, 5.0, 1.834807),
    (-8.9116, 0.25, None),  # 10
    (-8.5132, 0.9, 1.6727),
    (26.3603, 4.7, None),
    (30.4201, 4.0, 1.882997),
    (169.6677, 2.48, None),
    (INF, 2.8, 1.55),  # 15
    (INF, 6.69497, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465195B2/table-14")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
