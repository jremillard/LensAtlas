"""Small fisheye lens, 5 elements, 0.48 mm, f/2.24. Optiland 0.7.1.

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
    2: (-3.6673, 0.005912, -1.212e-05, -3.094e-06, 2.243e-09),
    4: (-1.8884, 0.01686, 0.002943, 9.396e-05, -0.0001017),
    6: (-0.4719, 0.01215, -0.00291, 0.0004902, -0.0002838),
    10: (-0.5381, -0.03476, 0.3167, -0.5421, 0.0),
    11: (-154.8999, 0.3382, -0.05465, 2.429, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.458, 0.8, 1.5251),  # 1
    (4.691, 2.753, None),
    (42.181, 0.6, 1.5251),
    (1.519, 1.62, None),
    (-25.338, 0.7, 1.5251),  # 5
    (1.469, 0.444, None),
    (2.558, 4.3, 1.9068),
    (8.657, 0.239, None),
    (INF, 0.05, None),
    (0.891, 1.151, 1.5891),  # 10
    (-5.0, 0.718, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-15")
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
