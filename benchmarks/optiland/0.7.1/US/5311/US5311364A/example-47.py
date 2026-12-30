"""Reproduction lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.144502, 3.62575e-07, 1.50066e-09, 1.99823e-10, -4.09608e-13),
    5: (0.048302, 1.05777e-05, 3.15461e-08, 1.12625e-10, -8.09483e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.221, 6.722, 1.72916),  # 1
    (81.984, 3.083, 1.78472),
    (42.237, 0.1, None),
    (17.517, 3.44, 1.84666),
    (11.326, 9.638, None),  # 5
    (-8.455, 2.519, 1.74077),
    (-11.193, 0.1, None),
    (-132.986, 1.0, 1.68893),
    (62.563, 5.543, 1.72916),
    (-20.507, 26.473, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.02369, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-47")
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
