"""Camera lens, 5 elements, 16.276 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.7753, -0.00026132, -5.0403e-06, 5.4604e-08, -2.1957e-09, 2.7354e-11),
    2: (-0.5435, -0.00050086, -1.1586e-05, 1.2826e-07, -5.8298e-09, 1.1735e-10),
    4: (0.0, -0.00020722, -5.2275e-06, -1.3882e-07, 1.3956e-09, -1.6988e-10),
    5: (0.0, -9.9322e-05, -2.7354e-06, -1.2137e-07, 1.8727e-09, -4.6946e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.4964, 3.4715, 1.59),  # 1
    (7.1246, 6.7983, None),
    (INF, 0.1, None),
    (21.9898, 4.9977, 1.59),
    (-12.593, 0.1, None),  # 5
    (11.8571, 2.8742, 1.5),
    (-21.6696, 4.8, 1.67),
    (7.018, 0.7613, None),
    (10.346, 5.29, 1.75),
    (14.2351, 0.5, None),  # 10
    (INF, 0.55, 1.52),
    (INF, 2.0, None),
    (INF, 0.5, 1.52),
    (INF, 1.1098, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 10, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[9:-1])
print(json.dumps(out))
