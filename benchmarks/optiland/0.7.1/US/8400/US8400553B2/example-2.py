"""Miniature camera lens, 4 elements, 3.73 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.341349, -0.02007021, -0.01106055, -0.01689879, -0.00650242, 0.02140298),
    2: (-1.16049, 0.01682378, -0.04383945, 0.03964886, -0.01395177, -0.01142177),
    3: (0.0, -0.04114429, 0.01786467, 0.02697927, -0.01414375, -0.003818521),
    4: (-4.744118, 0.004082183, 0.003758854, 0.005057272, 0.0001194627, -0.001128436),
    5: (-79.06663, 0.04251624, -0.01457058, 0.003185188, -0.0002189525, 5.645028e-06),
    6: (-4.018732, -0.02968394, 0.01986753, -0.005355328, 0.002209976, -0.000355511),
    7: (-3.511554, -0.0774555, 0.01323251, -5.785716e-05, -0.0001231717, 5.863425e-06),
    8: (-4.292538, -0.04398945, 0.009289002, -0.001866142, 0.0002012559, -8.588492e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.5261, 1.067, 1.5311),  # 1
    (-2.0367, 0.098, None),
    (170.3, 0.566, 1.607),
    (1.8725, 0.572, None),
    (-6.9959, 0.928, 1.5311),  # 5
    (-1.2773, 0.098, None),
    (3.0277, 0.718, 1.5311),
    (1.0489, 0.873, None),
    (INF, 0.5, 1.5168),
    (INF, 0.033454, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8400553B2/example-2")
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
