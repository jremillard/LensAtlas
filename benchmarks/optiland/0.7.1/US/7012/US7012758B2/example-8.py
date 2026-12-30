"""Wide-angle projection lens for a mirror chip, 7.14 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.90018, -1.77889e-05, -2.93396e-08, -9.57305e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (47.3104, 2.3, 1.623),  # 1
    (24.959, 8.1185, None),
    (40.799, 1.7, 1.6584),
    (19.9337, 7.0755, None),
    (26.3703, 2.5, 1.5305),  # 5
    (11.9003, 58.3771, None),
    (96.4767, 2.0667, 1.7552),
    (-270.38, 0.21, None),
    (29.7091, 3.4743, 1.5814),
    (876.724, 12.8879, None),  # 10
    (INF, 2.5627, None),
    (-33.4387, 1.0, 1.8061),
    (17.9191, 3.1606, 1.4875),
    (-24.2685, 12.5915, None),
    (-134.998, 1.0, 1.8061),  # 15
    (26.1054, 5.9772, 1.4875),
    (-26.6334, 0.2, None),
    (32.6139, 4.3393, 1.4875),
    (-82.5484, 0.2, None),
    (78.6429, 3.433, 1.497),  # 20
    (-50.6129, 2.0083, None),
    (INF, 21.41, 1.5168),
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-8")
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
