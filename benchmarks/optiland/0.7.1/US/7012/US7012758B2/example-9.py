"""Wide-angle projection lens for a mirror chip, 7.14 mm, F/3.5. Optiland 0.7.1.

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
    6: (-0.88976, -1.7115e-05, -2.42336e-08, -1.11192e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (48.4482, 2.3, 1.623),  # 1
    (24.8647, 7.8107, None),
    (39.2802, 1.7, 1.6584),
    (20.0139, 6.5493, None),
    (25.6996, 2.5, 1.5305),  # 5
    (11.892, 58.0282, None),
    (88.418, 2.4184, 1.7552),
    (-117.869, 0.6847, None),
    (31.23, 2.4112, 1.5814),
    (123.135, 12.7398, None),  # 10
    (INF, 0.5901, None),
    (-27.6918, 1.0, 1.8061),
    (29.6722, 0.25, None),
    (41.3196, 2.9504, 1.4875),
    (-17.8513, 15.1824, None),  # 15
    (-132.455, 1.0, 1.8061),
    (22.3135, 6.1843, 1.4875),
    (-27.4063, 0.2, None),
    (30.4105, 3.8739, 1.4875),
    (-222.224, 0.2, None),  # 20
    (80.8975, 3.713, 1.497),
    (-40.6357, 2.0082, None),
    (INF, 21.41, 1.5168),
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),  # 25
    (INF, 0.5, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-9")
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
