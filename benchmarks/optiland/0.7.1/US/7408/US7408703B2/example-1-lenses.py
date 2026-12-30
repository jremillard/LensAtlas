"""All-round camera, middle picture through lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.037  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.814, -0.001304, -0.003388, 0.0004371, -7.611e-05),
    12: (7.287, -0.01214, 0.0006983, -0.0002812, 1.681e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.051, 0.44, 1.84666),  # 1
    (1.522, 1.76, None),
    (3.826, 1.1, 1.5168),
    (-5.316, 3.68, None),
    (INF, 0.15, None),  # 5
    (-1.292, 1.1, 1.84666),
    (1.867, 1.69, 1.72916),
    (-3.223, 0.11, None),
    (5.759, 1.62, 1.72916),
    (-6.777, 0.11, None),  # 10
    (3.97, 1.62, 1.52404),
    (-11.959, 0.37, None),
    (INF, 2.0, 1.5168),
    (INF, 1.0532, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7408703B2/example-1-lenses")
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
