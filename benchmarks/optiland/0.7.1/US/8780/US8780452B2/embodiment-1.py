"""Zoom lens, 9 elements, 4.9 to 41.67 mm, f/3.34 to 6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.35, 8.996, 5.434, 3.994),
    2: (7.658, 4.338, 14.301, 2.55),
    3: (15.446, 0.759, 18.89, 2.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.4355e-05, 9.6092e-10, -2.9194e-10, 0.0),
    4: (0.0, -2.3596e-05, 3.8225e-06, -2.3109e-07, 0.0),
    5: (0.0, -0.00021372, 7.1355e-08, 2.3251e-06, -1.4992e-07),
    11: (0.0, -0.0006393, -1.6474e-05, 4.3378e-06, -6.9696e-07),
    16: (0.0, 9.1687e-05, -1.7831e-05, -6.0418e-07, 0.0),
    17: (0.0, 0.00031208, -4.1992e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (19.406, 0.6, 1.8467),  # 1
        (14.066, 2.91, 1.6188),
        (-89.35, d3, None),
        (95.0, 0.3, 1.8014),
        (4.59, 2.27, None),  # 5
        (-9.11, 0.4, 1.6968),
        (41.3, 0.23, None),
        (13.01, 0.99, 1.9459),
        (211.5, d9, None),
        (INF, -0.35, None),  # 10
        (4.869, 2.6, 1.8344),
        (18.15, 0.6, 1.9229),
        (4.314, 0.22, None),
        (7.77, 1.4, 1.5831),
        (-9.79, d15, None),  # 15
        (14.884, 1.46, 1.5247),
        (-58.972, d17, None),
        (INF, 0.3, 1.5168),
        (INF, 1.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8780452B2/embodiment-1")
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
