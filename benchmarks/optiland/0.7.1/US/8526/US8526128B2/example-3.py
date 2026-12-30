"""Camera lens, 8 elements, 18.3 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (INF, 3.81, 15.9),
    2: (200.0, 3.41, 17.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 6.848e-05, -1.392e-06, 1.123e-08, -4.372e-11, 6.571e-14),
    2: (-0.118, 7.334e-05, 5.982e-08, -3.967e-08, 5.909e-10, -3.021e-12),
    15: (0.0, 8.333e-05, -3.402e-07, 1.633e-08, -1.82e-10, 8.154e-13),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (30.65, 1.2, 1.5163),  # 1
        (9.52, 6.7, None),
        (INF, 1.0, 1.74),
        (41.99, 0.7, None),
        (18.53, 2.5, 1.8348),  # 5
        (-721.82, 2.2, None),
        (INF, d7, None),
        (22.29, 3.9, 1.8348),
        (-12.82, 1.0, 1.6034),
        (31.75, 3.3, None),  # 10
        (-11.5, 0.9, 1.8081),
        (1396.54, 2.5, 1.8348),
        (-17.07, 0.1, None),
        (-120.59, 2.2, 1.8014),
        (-25.01, d15, None),  # 15
        (INF, 2.5, 1.5168),
        (INF, 0.415285, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-3")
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
