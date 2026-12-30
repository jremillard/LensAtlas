"""Miniature camera lens, 6 elements, 4.283 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0172, 0.00804, -0.00918, -0.0163),
    3: (0.0, -0.146, 0.103, -0.101, -0.00192),
    4: (0.0, -0.231, 0.0613, -0.0576, -0.0418),
    5: (0.0, -0.226, -0.0447, 0.0397, -0.000793),
    6: (0.0, -0.125, -0.0646, 0.0339, 0.0202),
    7: (0.0, 0.00766, -0.014, -0.00764, 0.00638),
    8: (0.0, 0.113, 0.0336, 0.00454, 5.67e-05),
    9: (0.0, -0.0305, 0.0526, -0.000159, -0.00391),
    10: (0.0, -0.0825, 0.00705, -0.00365, 0.000273),
    11: (0.0, 0.0991, -0.0656, 0.0219, -0.00289),
    12: (0.0, 0.0349, -0.0959, 0.0451, -0.00724),
    13: (0.0, -0.102, 0.0168, -0.00161, 6.67e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.373, 0.431, 1.544),
    (5.456, 0.151, None),
    (3.291, 0.435, 1.544),
    (7.298, 0.13, None),  # 5
    (-11.917, 0.486, 1.544),
    (-1.881, 0.153, None),
    (-1.322, 0.399, 1.632),
    (-8.22, 0.254, None),
    (6.739, 0.98, 1.583),  # 10
    (-1.743, 0.581, None),
    (-2.388, 0.3, 1.555),
    (2.818, 0.3, None),
    (INF, 0.3, 1.516),
    (INF, 0.6, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9046672B2/embodiment-13")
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
