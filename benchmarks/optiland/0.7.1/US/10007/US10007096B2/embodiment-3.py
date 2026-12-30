"""Infrared lens, 3 elements, 1.076 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.054  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.11143, -0.26472, 2.4231, -32.15, 178.01, -640.89, 845.68),
    4: (4558.4, -0.43381, 10.284, -140.21, 978.52, -3347.3, 4165.9),
    5: (-0.50524, 3.037, -10.318, -14.086, 887.9, -4065.5, 5709.9),
    6: (-1.4714, -0.49828, 6.5987, -76.651, 464.47, -1076.6, 850.55),
    7: (-12.397, 2.6913, -23.621, 128.91, -468.25, 959.65, -866.98),
    8: (-6.4401, -0.45859, 5.1313, -36.777, 117.97, -195.49, 125.66),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.054, None),  # 1
    (INF, 0.054, None),
    (0.876, 0.358, 1.535),
    (-37.188, 0.211, None),
    (-0.412, 0.213, 1.6272),  # 5
    (-0.453, 0.03, None),
    (0.626, 0.254, 1.6272),
    (0.764, 0.333, None),
    (INF, 0.21, 1.517),
    (INF, 0.131, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10007096B2/embodiment-3")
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
