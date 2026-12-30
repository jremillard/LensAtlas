"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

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
    1: (-0.017628, -9.58682e-07, 2.15373e-09, -2.98307e-11, -2.21943e-13),
    4: (-0.039724, -3.22412e-06, 7.6097e-09, 2.11926e-10, 4.32071e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.512, 6.186, 1.72916),  # 1
    (98.47, 3.453, 1.78472),
    (47.241, 0.1, None),
    (16.745, 3.475, 1.84666),
    (10.78, 9.712, None),  # 5
    (-8.557, 2.547, 1.74077),
    (-11.392, 0.1, None),
    (-134.203, 1.0, 1.68893),
    (63.424, 5.511, 1.72916),
    (-20.519, 26.259, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.087668, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-29")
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
