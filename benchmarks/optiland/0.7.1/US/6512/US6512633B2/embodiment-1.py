"""Camera lens, 12 elements, 235 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    19: (0.0, 9.8497e-07, -3.4633e-10),
    20: (0.0, -3.5028e-08, -2.5074e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (109.165, 12.746, 1.4952),  # 1
    (-235.801, 0.335, None),
    (97.249, 11.551, 1.4952),
    (-630.979, 3.0, None),
    (-258.395, 2.947, 1.6942),  # 5
    (129.673, 62.136, None),
    (-594.849, 1.992, 1.65446),
    (3603.604, 1.075, None),
    (79.232, 3.186, 1.60331),
    (154.874, 2.39, None),  # 10
    (-910.026, 5.178, 1.71736),
    (-60.834, 1.474, 1.60311),
    (142.908, 3.0, None),
    (-186.598, 1.354, 1.67),
    (73.964, 16.33, None),  # 15
    (INF, 3.0, None),
    (55.444, 6.0, 1.5817),
    (-71.284, 1.2, 1.80741),
    (-130.133, 1.144, None),
    (70.937, 4.0, 1.7725),  # 20
    (41.243, 5.0, None),
    (-59.589, 2.0, 1.7106),
    (-46.43, 7.391, None),
    (INF, 1.434, 1.5168),
    (INF, 65.453722, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-1")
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
