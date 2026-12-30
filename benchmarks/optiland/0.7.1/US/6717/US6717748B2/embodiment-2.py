"""Camera lens, 4 elements, 6.4 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-7.8158, -0.0065629, -0.0018521, 0.0, 0.0),
    9: (-5.8074, -0.00086045, -0.0018578, 0.00016695, -3.0849e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.5355, 2.8, 1.80518),  # 1
    (18.653, 1.18, None),
    (9.4426, 0.79, 1.71736),
    (1.9538, 2.36, None),
    (INF, 0.5, None),  # 5
    (4.4042, 4.3, 1.58913),
    (-4.166, 0.24, None),
    (9.212, 1.4, 1.50848),
    (7.1098, 4.13, None),
    (INF, 1.3, 1.5168),  # 10
    (INF, 0.002439, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6717748B2/embodiment-2")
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
