"""Infrared lens with four plastic lenses, 4 elements, 2.11 mm, f/1.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.2116, -0.051799, -0.10484, 0.40769, -0.59697, 0.29788, -0.14188, 0.075628),
    4: (-0.84759, -0.21665, -0.066371, 0.32704, -0.63087, 0.39685, -0.12803, 0.08037),
    5: (-0.19058, -0.14131, 0.00060706, 0.21486, -0.88372, 1.2274, -0.65417, 0.12615),
    6: (-0.18903, -0.045148, 0.31591, -1.2755, 1.923, -1.757, 0.93842, -0.19343),
    7: (-153.47, -0.01961, 1.2094, -6.2331, 15.125, -20.617, 14.775, -4.5115),
    8: (-0.34918, 0.62799, -1.5253, 2.7489, -2.7045, 1.3344, -0.36734, 0.18542),
    9: (-2.3306, -0.35894, -0.11429, 0.17494, 0.22891, -0.57268, 0.38333, -0.079528),
    10: (-4.6583, -0.073907, -0.38187, 0.74324, -0.78769, 0.45476, -0.13121, 0.012585),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.237, None),  # 1
    (INF, -0.237, None),
    (1.126, 0.334, 1.6164),
    (1.086, 0.193, None),
    (1.359, 0.551, 1.6164),  # 5
    (3.415, 0.346, None),
    (-2.895, 0.287, 1.6164),
    (-1.26, 0.035, None),
    (1.135, 0.287, 1.6164),
    (0.877, 0.494, None),  # 10
    (INF, 0.21, 1.51),
    (INF, 0.3, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11262560B2/embodiment-3")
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
