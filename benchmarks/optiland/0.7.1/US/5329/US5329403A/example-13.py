"""Document scanner lens, 2 aspheric elements, f/5.6, scaled to a focal length of 1, example 13, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, -19.76, -234.6, -20230.0, -631000.0),
    3: (0.0, -1.341, -67.49, 1505.0, -51570.0),
    5: (0.0, 0.3563, 3.945, -68.94, 334.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.087, None),  # 1
    (-0.4435, 0.2033, 1.6935),
    (-0.2642, 0.3638, None),
    (-0.8979, 0.0748, 1.586),
    (2.1864, 0.6833699, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329403A/example-13")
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
