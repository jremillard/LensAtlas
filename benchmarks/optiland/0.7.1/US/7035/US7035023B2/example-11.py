"""Miniature camera lens, 3 elements, 4.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (5.00738, -0.07954, 0.0287796, -0.309738, 0.255455),
    3: (-4.81855, -0.243287, 0.239557, -0.312325, 0.143942),
    4: (-3.06122, -0.0655253, 0.14367, -0.264191, 0.162563),
    5: (-64.069, 0.0289728, 0.0174279, -0.0122688, 0.00280179),
    6: (-6.04472, 0.00396381, 5.71391e-05, 5.57264e-06, -1.22618e-06),
    7: (-53.1874, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (3.226, 1.3, 1.583126),
    (-1.101, 0.31, None),
    (-0.792, 1.0, 1.81474),
    (-5.364, 0.44, None),  # 5
    (2.081, 1.45, 1.583126),
    (11.393, 0.5, None),
    (INF, 0.75, 1.51633),
    (INF, 0.947763, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-11")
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
