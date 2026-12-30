"""Wide-angle camera lens without ghost images, f/2.9, example 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.0026213, 0.0033911, -0.0069183, 0.0023388),
    4: (0.0, -0.048284, -0.087859, 0.05161, -0.099487),
    11: (0.0, -0.037973, -0.0026593, 0.0, 0.0),
    12: (0.0, 0.0065694, -0.00090537, 0.00041384, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.57, 0.354, 1.7292),  # 1
    (1.41, 0.885, None),
    (11.01, 0.312, 1.5346),
    (1.06, 0.491, None),
    (3.36, 1.729, 1.9229),  # 5
    (INF, 0.037, None),
    (INF, 0.363, None),
    (5.71, 1.217, 1.7292),
    (-1.22, 0.183, 1.9229),
    (-2.64, 0.037, None),  # 10
    (INF, 0.702, 1.5346),
    (-1.93, 0.551, None),
    (INF, 0.184, 1.5168),
    (INF, 1.386, None),
    (INF, 0.184, 1.5164),  # 15
    (INF, 0.195, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-6")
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
out["bf"] = focus(lens)
print(json.dumps(out))
