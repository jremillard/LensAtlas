"""Camera lens, 8 elements, 12.287 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d15, d17
    1: (INF, 2.1283, 15.903184),
    2: (152.1, 0.81692, 17.214584),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.00023503, -5.0402e-06, 4.6076e-08, -1.8927e-09, 0.0),
    14: (0.0, -7.6376e-05, 2.4694e-06, -7.1225e-09, 0.0, 0.0),
    15: (0.0, 5.5064e-05, 2.7701e-06, -1.3255e-08, 6.3187e-10, -5.5319e-12),
}  # fmt: skip


def rows(d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (18.991, 1.3, 1.741),  # 1
        (8.7, 2.813, None),
        (15.201, 1.5, 1.497),
        (7.248, 2.82, None),
        (12.268, 2.842, 1.90366),  # 5
        (105.059, 2.275, None),
        (-18.65, 1.64, 1.48749),
        (-11.455, 1.263, None),
        (INF, 2.207, None),
        (-6.945, 0.7, 1.84666),  # 10
        (-59.552, 0.1, None),
        (109.913, 4.256, 1.72916),
        (-9.978, 0.1, None),
        (-22.042, 2.25, 1.53113),
        (-12.471, d15, None),  # 15
        (24.893, 3.806, 1.53113),
        (-137.292, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248716B2/example-3")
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
