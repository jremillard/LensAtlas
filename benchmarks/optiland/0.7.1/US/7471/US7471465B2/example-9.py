"""Small fisheye lens, 5 elements, 0.48 mm, f/2.16. Optiland 0.7.1.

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
    2: (-8.0725, 0.006017, -6.593e-06, -2.872e-06, 1.703e-08),
    4: (-1.9106, 0.01443, 0.002026, 0.0001312, -3.617e-05),
    6: (-0.6051, -0.009441, -0.004057, 0.001013, -9.762e-05),
    10: (-0.9132, -0.1158, 0.5043, -0.8537, 0.0),
    11: (-1.7112, 0.1911, -0.1687, 0.8176, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.435, 0.8, 1.5251),  # 1
    (5.798, 2.749, None),
    (48.856, 0.6, 1.5251),
    (1.482, 1.496, None),
    (-11.157, 0.7, 1.5251),  # 5
    (1.579, 0.234, None),
    (2.503, 4.3, 1.9068),
    (3.628, 0.05, None),
    (INF, 0.05, None),
    (0.952, 1.626, 1.5891),  # 10
    (-1.219, 0.698, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-9")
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
