"""Camera lens, 13 elements, 65 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 2.316e-06, -1.036e-09, -7.878e-13, 1.079e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.551, None),  # 1
    (554.31, 4.31, 1.69901),
    (82.937, 7.67, None),
    (1539.9, 8.05, 1.80527),
    (-185.67, 4.67, 1.81605),  # 5
    (-188.36, 7.281, None),
    (52.33, 16.11, 1.61803),
    (11548.0, 0.11, None),
    (70.795, 4.2, 1.71743),
    (55.033, 2.534, None),  # 10
    (42.474, 4.27, 1.80527),
    (35.481, 7.82, 1.81605),
    (46.639, 4.79, None),
    (183.02, 4.2, 1.55839),
    (25.119, 9.8, None),  # 15
    (INF, 9.71, None),
    (-23.041, 4.2, 1.65416),
    (39.525, 16.23, 1.61803),
    (-44.668, 0.35, None),
    (64.473, 10.02, 1.60303),  # 20
    (-240.57, 0.21, None),
    (466.39, 7.51, 1.60303),
    (-88.45271, 0.1, None),
    (91.728, 4.2, 1.81605),
    (27.982, 16.46, 1.61803),  # 25
    (-128.64, 39.014, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7446944B2/lens-table-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
