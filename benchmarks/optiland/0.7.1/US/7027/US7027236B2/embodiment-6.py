"""Document scanner lens, 5 elements, 45.321 mm, f/4.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-25.56561, 9.06106e-06, 7.22264e-07, -9.79896e-09, 8.46917e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.35, 4.81, 1.52033),  # 1
    (58.6, 0.1, None),
    (11.39, 4.4, 1.72793),
    (22.08, 1.5, 1.74707),
    (6.63, 4.77, None),  # 5
    (INF, 3.98, None),
    (-19.4, 1.08, 1.69415),
    (-42.78, 1.76, None),
    (-139.0, 6.48, 1.51872),
    (-11.3, 33.51028, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7027236B2/embodiment-6")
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
