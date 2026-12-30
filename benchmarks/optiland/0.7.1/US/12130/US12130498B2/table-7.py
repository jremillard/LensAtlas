"""Wide-angle lens, 7 elements, 1.342 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (146.202, 9.084e-05, -0.00024868, 1.888e-05, -6.7321e-07, 9.5429e-09),
    4: (-0.8818, 0.014985, 0.00040308, 0.00014002, -0.00019198, 1.0132e-05),
    7: (95.8612, -0.0030058, 0.0005182, -0.0019007, -8.1632e-05, 0.00014521),
    8: (-99.5624, 0.0035544, -0.0034255, -0.0068864, 1e-05, 0.0037287),
    10: (2.5698, 0.0023997, -0.0067708, 0.011009, -0.14434, 0.011024),
    11: (-0.823, -0.0663, -0.02236, -0.039044, 0.024753, -0.0011965),
    12: (8.1979, -0.0077873, 0.00032569, 0.00069049, 4.1945e-05, -3.2958e-05),
    13: (-10.9002, 0.00079914, 0.0018867, 7.0692e-05, -1.6079e-05, 4.3805e-06),
    14: (0.5791, 0.0084326, 0.0012698, 0.00061964, -0.0001248, 1.8948e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.8, 1.0, 1.77),  # 1
    (4.0, 2.8, None),
    (57.0, 0.86, 1.51),
    (1.5, 1.9, None),
    (11.6, 1.89, 1.92),  # 5
    (-6.8, 0.1, None),
    (-20.0, 0.7, 1.51),
    (11.1, 0.05, None),
    (INF, 0.1, None),
    (3.6, 2.2, 1.54),  # 10
    (-1.3, 0.55, 1.64),
    (-14.9, 0.3, None),
    (4.15, 1.7, 1.54),
    (-3.7, 1.05, None),
    (INF, 0.55, 1.52),  # 15
    (INF, 0.1, None),
    (INF, 0.4, 1.52),
    (INF, 0.884776, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12130498B2/table-7")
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
