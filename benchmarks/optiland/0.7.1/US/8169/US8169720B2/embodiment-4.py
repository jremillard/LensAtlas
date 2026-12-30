"""Wide-angle lens with rear focus, 5 elements, 17.8 mm, f/2. Optiland 0.7.1.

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
    1: (INF, 4.999, 23.01),
    2: (100.01, 1.926, 26.08),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.682e-05, -2.23e-07, 6.111e-10),
    2: (0.0, -5.488e-07, -2.531e-07, -2.43e-09),
    9: (0.0, -2.638e-05, 1.278e-08, 0.0),
    10: (0.0, 2.645e-05, -1.278e-08, 1.43e-10),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (57.055, 1.8, 1.80466),  # 1
        (12.274, 11.264, None),
        (24.829, 5.8, 1.883),
        (-103.689, 10.478, None),
        (INF, d5, None),  # 5
        (-11.782, 1.5, 1.71736),
        (46.196, 4.0, 1.72916),
        (-16.723, 0.1, None),
        (41.758, 4.6, 1.497),
        (-20.012, 0.0, None),  # 10
        (INF, 2.45, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8169720B2/embodiment-4")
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
