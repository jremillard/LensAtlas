"""Wide-angle lens with rear focus, 5 elements, 17.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d5, d12
    1: (INF, 4.999, 22.91),
    2: (99.71, 1.914, 25.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.773e-05, -3.44e-07, 1.196e-09),
    2: (0.0, -1.006e-05, -5.587e-07, -3.946e-09),
    9: (0.0, -3.905e-05, 6.491e-08, 0.0),
    10: (0.0, 3.419e-05, 2.932e-08, 5.83e-10),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (73.227, 1.8, 1.80466),  # 1
        (11.186, 7.394, None),
        (22.1, 5.7, 1.883),
        (-66.502, 8.991, None),
        (INF, d5, None),  # 5
        (-10.451, 1.5, 1.71736),
        (74.162, 3.6, 1.72916),
        (-15.646, 0.1, None),
        (53.258, 4.3, 1.497),
        (-15.544, 0.0, None),  # 10
        (INF, 2.45, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8169720B2/embodiment-2")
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
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
