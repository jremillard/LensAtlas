"""Camera lens, 9 elements, 18.3 mm, f/2.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d8, d17
    1: (INF, 3.44, 12.38),
    2: (200.0, 3.14, 14.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -9.824e-05, -2.028e-07, -1.981e-09, 2.483e-12, -1.441e-13),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (19.77, 0.9, 1.618),  # 1
        (8.6, 5.6, None),
        (-20.41, 0.8, 1.497),
        (-150.02, 0.1, None),
        (17.79, 2.9, 1.883),  # 5
        (-19.19, 0.8, 1.9229),
        (-58.99, 2.1, None),
        (INF, d8, None),
        (21.71, 3.0, 1.883),
        (-13.58, 0.8, 1.5814),  # 10
        (19.03, 4.1, None),
        (-8.05, 0.8, 1.9229),
        (-22.78, 0.1, None),
        (247.87, 4.0, 1.816),
        (-13.61, 0.1, None),  # 15
        (-43.62, 1.9, 1.8513),
        (-29.2, d17, None),
        (INF, 2.5, 1.5168),
        (INF, 0.48729, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-5")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
