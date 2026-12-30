"""Camera lens, 8 elements, 11.5 mm, f/2.7 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.57  # no value depends on it

POSITIONS = {  # d8, d15, d19
    1: (8.77, 3.48, 2.87),
    2: (1.21, 2.08, 11.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (1.5147, 0.00059033, -0.00014898, 1.3786e-05, -4.0575e-07, 0.0),
    6: (1.6279, 0.0014782, -0.00053496, 5.5266e-05, 1.6653e-07, 0.0),
    7: (6.8331, -0.012404, 0.00055014, 3.3246e-05, -2.7146e-06, 0.0),
    8: (-0.0511, -0.017369, 0.0013593, -7.0714e-05, -6.3344e-07, 0.0),
    10: (0.151, -0.00010361, 2.716e-05, -2.027e-06, -2.0701e-07, 0.0),
    11: (-4.7208, 0.0038281, -0.00027497, 5.8583e-06, 0.0, 0.0),
    14: (-2.2129, 0.0052906, -0.00035823, 1.0711e-05, 0.0, 0.0),
    15: (23.3303, 0.0039729, 0.00022303, -4.5648e-06, 2.3406e-06, 0.0),
    16: (-15.57, 0.001481, 0.00031868, -1.0832e-05, 0.0, 0.0),
    17: (-0.4951, 0.0021002, 0.0010467, -0.00028037, 3.2895e-05, 0.0),
    18: (6.0634, -0.018384, 0.0035529, -0.00061768, 6.3764e-05, 0.0),
    19: (-10.4142, -0.015621, 0.0026914, -0.00039677, 3.9379e-05, -1.5602e-06),
}  # fmt: skip


def rows(d8, d15, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 4.5, 1.717),  # 1
        (INF, 1.8, None),
        (21.865, 1.06, 1.673),
        (861.94, 0.03, None),
        (8.834, 1.34, 1.535),  # 5
        (8.723, 0.67, None),
        (9.842, 0.82, 1.535),
        (3.485, d8, None),
        (INF, -0.1, None),
        (4.494, 1.77, 1.535),  # 10
        (-10.555, 0.47, None),
        (-27.731, 0.6, 1.762),
        (7.013, 0.2, None),
        (7.932, 1.66, 1.535),
        (-15.59, d15, None),  # 15
        (-6.972, 2.0, 1.65101),
        (-4.637, 0.12, None),
        (-7.692, 1.35, 1.535),
        (10.545, d19, None),
        (INF, 0.21, 1.5168),  # 20
        (INF, 0.431898, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12704700B2/table-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
