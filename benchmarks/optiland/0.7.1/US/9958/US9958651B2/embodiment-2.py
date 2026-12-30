"""Camera lens, 7 elements, 1.389 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.0003619, 6.185e-06, 0.0, 0.0, 0.0, 0.0),
    4: (-0.1727, 0.00078137, -6.159e-05, 0.0, 0.0, 0.0, 0.0),
    16: (-21.367, 0.0145, -0.005774, 0.0001636, 9.822e-05, -2.772e-05, -1.204e-06),
    17: (0.0, -0.005396, -0.00185, -0.000386, 1.373e-05, 1.911e-05, -2.231e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.572, 0.921, 1.79),  # 1
    (5.216, 3.351, None),
    (74.944, 0.9, 1.72),
    (3.087, 2.109, None),
    (INF, 3.23, 1.82),  # 5
    (INF, 3.23, 1.82),
    (INF, 0.3, None),
    (33.066, 1.643, 1.5),
    (-5.641, 4.029, None),
    (INF, 0.586, None),  # 10
    (5.85, 5.235, 1.82),
    (-5.119, 0.274, None),
    (-5.119, 0.547, 1.85),
    (2.899, 1.847, 1.81),
    (-13.156, 0.162, None),  # 15
    (4.709, 0.719, 1.86),
    (6.195, 0.236, None),
    (INF, 0.6, 1.52),
    (INF, 0.436, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9958651B2/embodiment-2")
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
