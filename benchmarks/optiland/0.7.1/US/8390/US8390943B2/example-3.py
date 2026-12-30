"""Camera lens, 7 elements, 17.35 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.81  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (INF, 1.83, 14.32),
    2: (154.7, 11.25, 4.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-0.004, -4.79269e-05, 1.82002e-07, -4.99154e-10),
    11: (-0.001, 1.0643e-05, 9.8906e-08, 0.0),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (34.037, 1.14, 1.48749),  # 1
        (9.032, 2.58, None),
        (22.452, 2.47, 1.834),
        (-21.023, 0.71, 1.56732),
        (54.684, 1.86, None),  # 5
        (INF, 4.61, None),
        (-9.114, 0.8, 1.75211),
        (160.635, 5.01, 1.72916),
        (-10.437, 0.13, None),
        (24.999, 2.8, 1.53071),  # 10
        (-25.191, d11, None),
        (44.007, 1.0, 1.5927),
        (28.619, d13, None),
        (INF, 4.05, 1.51633),
        (INF, 1.99, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390943B2/example-3")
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
