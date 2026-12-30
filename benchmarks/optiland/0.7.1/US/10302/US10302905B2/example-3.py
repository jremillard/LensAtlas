"""Camera lens, 10 elements, 104.99 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d20
    1: (INF, 20.0, 36.16199),
    2: (3042.6662, 15.14465, 41.01735),
    3: (860.2021, 5.15469, 51.0073),
}

ASPHERES = {  # surface: K, A4, A6
    9: (1.8015, -3.3309e-06, -2.52847e-09),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (67.1932, 13.533, 1.59201),  # 1
        (359.2303, 0.1, None),
        (57.5687, 6.5, 1.433852),
        (68.1172, 0.1, None),
        (45.4209, 14.9, 1.433852),  # 5
        (957.1515, 1.5952, None),
        (1254459.13, 2.7917, 1.57501),
        (31.8163, d8, None),
        (42.2905, 3.0, 1.5168),
        (49.3064, 8.46, None),  # 10
        (INF, 8.0, None),
        (-38.2116, 1.2, 1.60342),
        (48.6139, 1.1, None),
        (79.1234, 5.2, 1.755),
        (-64.0912, 0.1, None),  # 15
        (-158.4057, 4.0, 1.59319),
        (-41.0735, 2.6, None),
        (-24.626, 1.2, 1.58144),
        (97.9805, 6.2, 1.883),
        (-36.0234, d20, None),  # 20
        (INF, 2.0, 1.5168),
        (INF, 1.05592, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302905B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
