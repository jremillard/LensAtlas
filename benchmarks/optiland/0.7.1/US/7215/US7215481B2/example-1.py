"""Camera lens, 11 elements, 12.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9181, 2.2158e-05, 1.727e-08, 1.0768e-10, 0.0),
    14: (-2.876, 9.1181e-06, 1.1697e-08, -3.2446e-12, 2.1853e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.6504, 4.0, 1.7725),  # 1
    (14.0282, 22.94977, None),
    (79.9189, 2.0, 1.804),
    (20.1501, 1.5, None),
    (41.1144, 7.2206, 1.54814),  # 5
    (-12.9519, 2.0, 1.7725),
    (312.8052, 0.15, None),
    (55.6171, 7.8101, 1.80518),
    (-42.3338, 7.34522, None),
    (INF, 3.83282, None),  # 10
    (-60.8936, 2.0, 1.80518),
    (210.3818, 2.0, None),
    (-103.2315, 3.4446, 1.788),
    (-43.3899, 0.3248, None),
    (355.8635, 5.9879, 1.497),  # 15
    (-38.2367, 0.15, None),
    (-447.6224, 5.4317, 1.60311),
    (-40.0638, 0.15, None),
    (-283.3681, 2.0, 1.80518),
    (35.6465, 9.0405, 1.60311),  # 20
    (-33.7007, 30.0, None),
    (INF, 4.2, 1.51633),
    (INF, 2.5069, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215481B2/example-1")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[20:-1])
print(json.dumps(out))
