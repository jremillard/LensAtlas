"""Small fisheye lens, 5 elements, 0.48 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-7.8623, 0.005899, -7.473e-06, -3.025e-06, 7.785e-09),
    4: (-1.873, 0.01628, 0.002574, 0.0002187, -3.271e-05),
    6: (-0.6373, -0.01003, -0.005635, 0.0003955, -0.000395),
    10: (-0.9224, -0.1172, 0.5039, -0.8753, 0.0),
    11: (-1.9673, 0.202, -0.1685, 0.7978, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.801, 0.8, 1.5251),  # 1
    (5.393, 3.301, None),
    (43.535, 0.601, 1.5251),
    (1.414, 1.493, None),
    (-9.426, 0.698, 1.5251),  # 5
    (1.585, 0.268, None),
    (2.468, 2.5, 1.9068),
    (3.642, 0.073, None),
    (INF, 0.05, None),
    (0.948, 1.581, 1.5891),  # 10
    (-1.179, 0.687, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-16")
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
