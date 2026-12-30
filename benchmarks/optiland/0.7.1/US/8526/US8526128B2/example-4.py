"""Camera lens, 8 elements, 18.3 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (INF, 3.93, 15.9),
    2: (200.0, 3.41, 17.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (3.782, 0.0002119, -3.985e-06, 3.189e-08, -1.666e-10, 0.0, 0.0, 0.0),
    2: (0.235, 0.0002716, -2.065e-06, -3.073e-08, 8.787e-10, -9.428e-12, 0.0, 0.0),
    14: (0.0, -9.174e-05, 9.423e-08, -1.11e-08, 1.83e-10, -3.459e-12, 3.667e-14, -1.729e-16),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (22.74, 1.2, 1.5891),  # 1
        (9.52, 6.0, None),
        (-23.31, 1.0, 1.738),
        (-240.38, 0.1, None),
        (25.75, 3.9, 1.8348),  # 5
        (-36.68, 2.1, None),
        (INF, d7, None),
        (21.88, 4.0, 1.8348),
        (-12.24, 1.0, 1.5927),
        (25.79, 3.2, None),  # 10
        (-12.03, 0.9, 1.8081),
        (-226.3, 2.3, 1.8348),
        (-16.65, 0.1, None),
        (-61.77, 2.2, 1.8014),
        (-22.31, d15, None),  # 15
        (INF, 2.5, 1.5168),
        (INF, 0.51975, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-4")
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
