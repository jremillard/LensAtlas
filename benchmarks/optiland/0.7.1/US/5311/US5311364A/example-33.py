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
    1: (-0.010443, -5.98715e-07, 2.00529e-09, -4.13581e-12, -1.12304e-13),
    5: (0.015159, 3.43273e-06, 4.7861e-08, 3.96971e-10, -5.5749e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.019, 7.42, 1.816),  # 1
    (112.173, 2.731, 1.82588),
    (36.474, 0.105, None),
    (15.106, 2.358, 1.847),
    (10.53, 10.06, None),  # 5
    (-8.675, 1.898, 1.847),
    (-11.057, 0.253, None),
    (-83.275, 1.997, 1.81583),
    (118.26, 5.356, 1.81782),
    (-20.277, 27.275, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.114599, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-33")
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
