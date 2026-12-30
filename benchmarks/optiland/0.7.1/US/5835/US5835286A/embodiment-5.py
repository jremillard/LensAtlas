"""Camera lens, 8 elements, 50.5 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.469e-06, -5.3788e-09, 3.4127e-12, -9.0336e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (48.1869, 1.9, 1.53113),  # 1
    (37.4228, 0.1, None),
    (28.0189, 11.4661, 1.80518),
    (24.3263, 2.3008, None),
    (39.6527, 1.9, 1.80518),  # 5
    (19.4442, 7.2822, 1.618),
    (127.9057, 2.746, None),
    (INF, 2.9687, None),
    (-103.1902, 1.9962, 1.59551),
    (30.4862, 5.8361, 1.7725),  # 10
    (-690.9782, 0.1, None),
    (74.4967, 9.1718, 1.7725),
    (-48.7209, 22.975, None),
    (-21.984, 1.9, 1.48749),
    (-136.2105, 7.058629, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-5")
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
