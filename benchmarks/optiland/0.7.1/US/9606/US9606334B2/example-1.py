"""Wide-angle lens, 7 elements, 2.314 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.000287279, 3.97431e-08, 1.00975e-12, 1.89295e-17, 2.8291e-22),
    4: (0.0, 0.000287279, 3.97431e-08, 1.00975e-12, 1.89295e-17, 2.8291e-22),
    9: (0.0, -0.000663574, 1.26971e-09, 5.56467e-14, 4.83322e-19, 0.0),
    10: (0.0, 0.000957566, 3.78546e-09, -4.77653e-15, -1.4872e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.6292, 1.0, 1.50956),  # 1
    (2.6725, 1.3, None),
    (9.6292, 1.0, 1.50956),
    (2.6725, 1.3, None),
    (-7.6693, 2.5, 1.50596),  # 5
    (-5.6728, 0.45, None),
    (3.8962, 0.75, 1.85026),
    (2.7669, 0.1, None),
    (3.3088, 2.87, 1.50956),
    (-4.3181, 0.1, None),  # 10
    (INF, 0.92, None),
    (8.784, 2.3, 1.804),
    (-3.3405, 0.18, None),
    (-2.9194, 1.0, 1.92286),
    (-15.4653, 0.2, None),  # 15
    (INF, 0.3, 1.51633),
    (INF, 1.73, None),
    (INF, 0.5, 1.51633),
    (INF, 0.209, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9606334B2/example-1")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[14:-1])
print(json.dumps(out))
