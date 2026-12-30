"""Camera lens, 10 elements, 18.3 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.92  # no value depends on it

POSITIONS = {  # object distance, d10, d18
    1: (INF, 5.03, 14.5),
    2: (200.0, 4.92, 16.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1284, 2.211e-05, -9.313e-07, 1.637e-08, -2.689e-10),
    18: (-27.846, -6.811e-05, 1.598e-06, -1.011e-08, 3.747e-11),
}  # fmt: skip


def rows(d10, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (23.74, 1.0, 1.4875),  # 1
        (8.45, 3.1, None),
        (20.93, 1.2, 1.8503),
        (39.97, 2.0, None),
        (-25.35, 1.3, 1.497),  # 5
        (-18.5, 0.1, None),
        (-18.19, 0.9, 1.6398),
        (14.61, 2.6, 1.883),
        (-38.52, 2.2, None),
        (INF, d10, None),  # 10
        (22.62, 4.0, 1.883),
        (-16.98, 0.8, 1.6129),
        (31.37, 2.6, None),
        (-22.16, 0.8, 1.8467),
        (32.82, 3.4, 1.8348),  # 15
        (-28.49, 0.1, None),
        (-91.68, 2.0, 1.854),
        (-27.85, d18, None),
        (INF, 2.5, 1.5168),
        (INF, 0.49823, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-14")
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
