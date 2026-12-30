"""Lens for one eye of a stereo endoscope, 7 elements, 1.997 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d11, d14
    1: (34.2, 0.89, 0.82),
    2: (52.4, 0.79, 0.92),
    3: (114.0, 0.69, 1.02),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.284, 0.00168509, -0.00160078),
    10: (0.0, -0.00336652, -0.000166125),
    11: (0.0, 0.00459119, -0.000235695),
}  # fmt: skip


def rows(d11, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.57, 1.76823),  # 1
        (INF, 0.57, None),
        (INF, 0.57, 1.883),
        (1.824, 0.91, None),
        (-18.683, 2.72, 1.497),  # 5
        (-7.381, 0.11, None),
        (5.073, 1.6, 1.8061),
        (-16.634, 0.34, None),
        (INF, 0.34, None),
        (45.292, 1.37, 1.7645),  # 10
        (-4.718, d11, None),
        (18.854, 0.4, 1.89286),
        (2.28, 1.14, 1.59522),
        (-22.92, d14, None),
        (8.328, 1.14, 1.883),  # 15
        (13.94, 0.68, None),
        (INF, 0.46, 1.51633),
        (INF, 0.02, 1.51),
        (INF, 0.46, 1.61061),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11156809B2/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
