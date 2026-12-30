"""Camera lens, 14 elements, 34.99 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.78728e-07, -4.04098e-10, -1.55464e-12, 0.0),
    24: (0.0, -3.64515e-05, -4.06368e-08, 3.81507e-10, -2.29968e-12),
    25: (0.0, -6.18765e-06, 3.3366e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (106.276, 1.5, 1.497),  # 1
    (25.58, 7.86, None),
    (95.325, 1.8, 1.437),
    (40.096, 6.29, None),
    (-223.029, 2.0, 1.80809),  # 5
    (57.287, 8.09, 1.88202),
    (-73.311, 5.0, None),
    (56.012, 4.11, 2.00069),
    (167.028, 2.0, None),
    (100.0, 10.0, 1.437),  # 10
    (-48.284, 2.0, 1.64769),
    (38.54, 4.0, None),
    (69.805, 10.0, 1.55032),
    (-39.476, 0.0, None),
    (INF, 2.0, None),  # 15
    (49.958, 2.98, 1.95906),
    (100.0, 1.5, 1.78466),
    (28.757, 10.71, None),
    (29.2, 7.47, 1.72916),
    (-102.92, 2.0, None),  # 20
    (123.941, 2.0, 1.90366),
    (22.966, 7.08, 1.497),
    (-500.0, 9.25, None),
    (-25.629, 1.5, 1.497),
    (-148.405, 9.0, None),  # 25
    (INF, 1.6, 1.5168),
    (INF, 1.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11536934B2/example-7")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[24:-1])
print(json.dumps(out))
