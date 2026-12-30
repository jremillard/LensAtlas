"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.001431, -3.6428e-06, 1.28349e-08, -4.91953e-10, 2.1378e-12),
    7: (-0.003178, 1.79e-06, -9.66198e-09, 1.98e-10, 2.9579e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.164, 7.074, 1.816),  # 1
    (109.122, 2.229, 1.84666),
    (35.275, 0.27, None),
    (13.354, 2.356, 1.84666),
    (9.923, 10.179, None),  # 5
    (-8.958, 1.95, 1.84666),
    (-11.563, 0.406, None),
    (-86.486, 2.308, 1.84666),
    (195.539, 5.657, 1.816),
    (-20.386, 28.381, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.006852767, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-70")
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
