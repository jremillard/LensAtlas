"""Projection lens, 7 elements, 170.05 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.651e-07, -3.532e-11, -6.293e-15, 9e-19),
    6: (0.0, -1.407e-07, -3.285e-11, -2.883e-15, 1e-18),
    10: (-6.0, 1.374e-07, -1.864e-12, -1.644e-15, 7e-19),
    11: (4.0, 3.263e-07, 2.697e-12, 4.279e-15, -4e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (103.914, 20.0, 1.59142),  # 1
    (188.949, 6.0, None),
    (160.632, 8.5, 1.72311),
    (93.944, 12.4, None),
    (112.0, 19.5, 1.49354),  # 5
    (137.0, 46.5, None),
    (124.915, 38.0, 1.59142),
    (-110.052, 7.0, 1.76168),
    (-182.929, 21.5, None),
    (630.0, 19.0, 1.49354),  # 10
    (730.0, 53.5, None),
    (-80.551, 7.0, 1.62409),
    (INF, 21.0, 1.4349),
    (INF, 7.0, 1.53604),
    (INF, -0.0006448313, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5066113A/embodiment-6")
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
