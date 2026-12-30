"""Wide-angle lens, 12 elements, 18.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d14
    1: (INF, 10.939, 4.902),
    2: (149.37, 11.91, 3.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.185e-05, -6.02e-08, -1.018e-10, -1.129e-12),
    21: (0.0, 3.628e-05, 1.797e-07, 8.524e-11, 0.0),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (30.132, 1.3, 1.7725),  # 1
        (15.858, 5.666, None),
        (30.134, 1.2, 1.804),
        (16.142, 0.2, 1.527),
        (13.143, 5.107, None),  # 5
        (46.067, 3.989, 1.64769),
        (-176.974, 0.2, None),
        (76.359, 1.3, 1.72916),
        (16.482, d9, None),
        (28.649, 7.0, 1.62004),  # 10
        (-31.272, 1.5, 1.804),
        (157.074, 0.2, None),
        (25.092, 5.0, 1.51742),
        (-40.407, d14, None),
        (38.435, 4.334, 1.48749),  # 15
        (-16.753, 1.4, 1.84666),
        (-41.279, 4.318, None),
        (-913.378, 1.3, 1.834),
        (23.412, 0.407, None),
        (29.213, 2.906, 1.58636),  # 20
        (-38.108, 36.401486, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6687061B2/embodiment-3")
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
