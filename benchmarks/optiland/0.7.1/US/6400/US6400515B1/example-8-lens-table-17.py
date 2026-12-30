"""Camera lens, 11 elements, 6.7 to 25.5 mm, f/2.28 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.835, 6.897, 2.918, 2.096, 2.745625),
    2: (8.235, 2.615, 1.023, 3.991, 2.748543),
    3: (10.806, 0.5, 0.2, 4.814, 2.762855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0003566, -4.8752e-06, 3.2922e-08, 0.0),
    7: (0.0, 0.00017663, 4.6973e-06, -3.3901e-07, 0.0),
    14: (0.0, 0.00044879, 1.4888e-05, -8.5281e-07, 5.7505e-08),
    17: (0.0, 6.2336e-05, -2.468e-05, 4.3821e-07, 0.0),
    18: (0.0, 0.00070776, -2.0433e-05, 8.023e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (39.393, 1.1, 1.8335),  # 1
        (23.154, 3.848, 1.48749),
        (-365.665, 0.1, None),
        (17.689, 2.663, 1.7545),
        (50.349, d5, None),  # 5
        (-125.878, 1.2, 1.7725),
        (8.661, 5.379, None),
        (-6.344, 0.743, 1.7725),
        (170.925, 1.109, 1.8335),
        (-13.808, d10, None),  # 10
        (INF, 0.5, None),
        (6.833, 1.797, 1.8491),
        (19.895, 1.0, 1.84666),
        (7.569, d14, None),
        (8.28, 3.123, 1.7545),  # 15
        (-24.676, 0.1, None),
        (68.278, 1.2, 1.84666),
        (6.577, 0.1, None),
        (6.36, 5.645, 1.57545),
        (-56.054, d20, None),  # 20
        (INF, 3.4, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6400515B1/example-8-lens-table-17")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
