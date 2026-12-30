"""Camera lens, 7 elements, 2.899 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0017141842, -1.4200034e-05, 7.4274515e-08, 0.0),
    4: (0.0, 0.0021344431, -1.0922261e-05, 8.6787095e-07, 5.7317018e-09),
    13: (0.048210538, -0.0008027797, 2.858659e-06, 9.3417374e-08, -6.1986286e-09),
    14: (0.41523018, -0.00048611796, -1.19598e-06, 5.0440347e-07, 9.9641583e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.14014, 1.218, 1.651),  # 1
    (8.89087, 5.659, None),
    (-10.0061, 1.358, 1.5831),
    (-14.15104, 0.609, None),
    (-31.25937, 0.629, 1.618),  # 5
    (4.37867, 1.269, None),
    (17.9224, 5.499, 1.8081),
    (-11.0551, 1.014, None),
    (INF, 0.748, None),
    (11.77016, 1.45, 1.9591),  # 10
    (4.99876, 4.977, 1.5952),
    (-6.0539, 0.199, None),
    (5.62, 3.17, 1.5831),
    (6.67583, 1.702, None),
    (INF, 0.4, 1.5168),  # 15
    (INF, 1.056, None),
    (INF, 0.5, 1.5168),
    (INF, 0.55, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105265B2/table-1")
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
