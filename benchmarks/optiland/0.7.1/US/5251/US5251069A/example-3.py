"""Small lens for an image sensor, 2 elements, 6.01 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it
DISTANCE = 308.434  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.784881, 0.00164109, 3.4221e-05, 0.0, 0.0),
    2: (-1.26037, -0.0149559, 0.0024646, 0.0, 0.0),
    3: (-0.966747, -0.0656687, 0.013579, -0.000486677, -0.000301009),
    4: (-7.8352, 0.000466273, -0.00800952, 0.00218457, -0.000192248),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.412, 5.94, 1.55),  # 1
    (14.137, 0.5, None),
    (2.903, 1.0, 1.55),
    (2.527, 0.5, None),
    (INF, 0.7, 1.51633),  # 5
    (INF, 0.2219, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
