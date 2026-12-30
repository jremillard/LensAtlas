"""Infrared projection lens, 4 elements, 4.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.30751, -0.0010014, 0.041447, -0.13627, -0.16963, 1.3831, -2.3696, 1.2103),
    4: (-0.82747, 0.0060922, 0.19652, -3.2552, 17.963, -48.798, 65.069, -34.413),
    5: (-0.016824, 0.018296, 0.066535, -1.3207, 9.5068, -33.256, 57.424, -38.75),
    6: (-70.384, 0.075911, 0.4667, -2.9461, 0.44903, 34.056, -92.66, 73.346),
    7: (-11.416, -1.3078, -44.991, 1663.7, -29956.0, 293240.0, -1483300.0, 3020700.0),
    8: (1.9567, 3.6756, -135.21, 4762.4, -94572.0, 1046100.0, -5962500.0, 13534000.0),
    9: (-100.0, -0.34264, -5.1362, 54.073, -288.42, 892.36, -1434.6, 916.68),
    10: (-0.71146, -0.47921, -1.5559, 21.561, -129.44, 387.32, -586.04, 349.41),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.335, None),  # 1
    (INF, -0.335, None),
    (1.01, 0.518, 1.6809),
    (1.733, 0.03, None),
    (1.663, 0.346, 1.6112),  # 5
    (4.872, 0.623, None),
    (-0.76, 0.256, 1.6112),
    (0.821, 0.451, None),
    (-3.535, 0.593, 1.6112),
    (-0.78, 0.51, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10459194B2/embodiment-6")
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
