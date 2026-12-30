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
    2: (-3.2769, 0.005222, -2.316e-05, -2.582e-06, 5.506e-08),
    4: (-5.2253, 0.002786, 0.001632, 0.0001544, -3.246e-05),
    6: (-0.6251, -0.0162, -0.003543, 0.001214, -9.27e-05),
    10: (-0.5508, -0.06853, 0.2573, -0.4854, 0.0),
    11: (-4.1447, 0.1545, -0.2089, 0.6974, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.024, 0.8, 1.5251),  # 1
    (9.741, 2.692, None),
    (95.87, 0.6, 1.5251),
    (2.075, 1.711, None),
    (-12.586, 0.7, 1.5251),  # 5
    (1.583, 0.315, None),
    (2.577, 3.003, 1.9068),
    (4.131, 1.5, None),
    (INF, 0.05, None),
    (1.141, 2.047, 1.5891),  # 10
    (-1.169, 0.5, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-18")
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
