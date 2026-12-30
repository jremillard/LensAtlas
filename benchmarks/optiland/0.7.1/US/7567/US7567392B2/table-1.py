"""Miniature camera lens, 3 elements, 5.21 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.7703, 0.01364, 0.001633, 0.001275, -0.0003069, 0.0, 0.0, 0.0, 0.0),
    2: (20.9484, -0.0152, -0.009725, 0.004909, -0.007542, 0.0, 0.0, 0.0, 0.0),
    4: (-0.8811, -0.0179, -0.05284, 0.1207, -0.2523, 0.2672, -0.1245, -0.02727, 0.0367),
    5: (0.2491, -0.01891, 0.04271, -0.01483, 0.004421, 0.0, 0.0, 0.0, 0.0),
    6: (-51.7785, -0.009479, 0.004576, -0.0005753, 2.747e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-21.2052, -0.01964, 0.0009486, 6.228e-05, -1.252e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.957, 1.14, 1.583),  # 1
    (5.652, 0.32, None),
    (INF, 0.78, None),
    (-1.345, 0.8, 1.821),
    (-1.83, 0.12, None),  # 5
    (3.989, 1.56, 1.53),
    (5.039, 1.22, None),
    (INF, 0.3, 1.517),
    (INF, 0.38, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7567392B2/table-1")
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
