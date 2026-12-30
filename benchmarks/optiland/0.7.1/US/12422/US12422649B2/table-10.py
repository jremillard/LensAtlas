"""Camera lens, 6 elements, 16.388 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.0318, -0.00014341, -2.4664e-06, -2.9068e-08, -1.5591e-09, 2.4521e-11),
    2: (-0.0325, -0.00013774, -3.8464e-06, -1.1905e-07, 1.5967e-09, 3.4658e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.4956, 3.5, 1.59),  # 1
    (13.5248, 0.5959, None),
    (20.375, 0.652, 1.65),
    (8.0569, 5.5063, None),
    (INF, 0.0, None),  # 5
    (27.2596, 6.3974, 1.74),
    (-13.7841, 0.1, None),
    (9.5146, 3.3054, 1.5),
    (-17.1735, 3.2279, 1.67),
    (7.101, 0.7613, None),  # 10
    (13.9471, 5.2316, 1.59),
    (20.3652, 0.5, None),
    (INF, 0.55, 1.52),
    (INF, 2.0, None),
    (INF, 0.5, 1.52),  # 15
    (INF, 1.2397, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-10")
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
# From surface 12, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))
