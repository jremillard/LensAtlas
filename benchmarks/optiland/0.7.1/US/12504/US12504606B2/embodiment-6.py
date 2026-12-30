"""Camera lens, 4 elements, 30.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.27965, 0.0002185238, 7.624195e-06, 5.354501e-07, -2.68195e-08, 3.694927e-09, -3.441012e-10),
    2: (0.0, 0.0005943938, 3.776041e-06, -1.241556e-06, -1.074285e-08, -1.855852e-09, 0.0),
    4: (0.0, -0.000100475, -3.231913e-07, -2.08694e-07, 4.535841e-07, 0.0, 0.0),
    5: (0.0679, -0.0004206158, 1.025803e-05, -1.189531e-05, 7.857699e-07, -2.191706e-08, 0.0),
    7: (-5.33868, -0.0006757157, -7.634305e-06, 1.267722e-05, -4.230004e-07, -6.054531e-08, 5.249441e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.375, 2.3, 1.5348),  # 1
    (-18.357, 0.05, None),
    (-27.485, 1.33, 1.61444),
    (5.896, 1.417, None),
    (6.625, 2.5, 1.65037),  # 5
    (-8.082, 0.05, None),
    (-10.356, 0.7, 1.63492),
    (5.965, 18.0, None),
    (INF, 0.11, 1.5168),
    (INF, 0.737, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12504606B2/embodiment-6")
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
