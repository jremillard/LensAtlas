"""Camera lens, 2 elements, 12 mm, f/1.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.4456, 5.873e-05, -4.876e-06, 3.531e-07, -7.729e-09),
    3: (0.0, -0.00485, -0.001929, -5.052e-06, 2.02e-05),
    4: (0.0, -0.01675, -0.001345, -1.626e-08, -1.222e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.5, 3.5, 1.48554),  # 1
    (36.381, 6.087, None),
    (3.884, 1.507, 1.48554),
    (2.831, 2.07, None),
    (INF, 0.54, 1.52),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4865435A/example-iv")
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
