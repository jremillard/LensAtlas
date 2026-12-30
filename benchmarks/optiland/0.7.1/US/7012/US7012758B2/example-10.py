"""Wide-angle projection lens for a mirror chip, 10.25 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.27499, 2.79341e-06, -5.17548e-10, -1.17149e-13, 3.94267e-16, -8.07877e-20),
    4: (-1.310755, 2.54059e-06, -1.42874e-10, -1.53145e-12, 1.60736e-15, -8.56735e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (85.9632, 5.0, 1.5891),  # 1
    (43.0787, 10.428, None),
    (92.6295, 4.0, 1.5305),
    (35.1836, 19.2246, None),
    (-183.499, 2.9, 1.5891),  # 5
    (44.329, 87.9838, None),
    (112.553, 4.3393, 1.8061),
    (-296.179, 44.1009, None),
    (42.8818, 1.6839, 1.7283),
    (79.9744, 7.8006, None),  # 10
    (INF, 7.817, None),
    (-44.9703, 1.4916, 1.8061),
    (49.1158, 3.2334, 1.4875),
    (-40.7475, 18.0791, None),
    (8009.62, 1.7962, 1.8061),  # 15
    (46.7178, 6.65, 1.4875),
    (-54.6184, 0.3, None),
    (103.512, 3.7037, 1.4875),
    (-119.308, 0.2, None),
    (48.8057, 5.8737, 1.4875),  # 20
    (-111.829, 7.1, None),
    (INF, 38.0, 1.6074),
    (INF, 3.0, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-10")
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
