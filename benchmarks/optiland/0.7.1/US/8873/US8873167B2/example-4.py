"""Wide-angle camera lens without ghost images, f/2.2, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0048044, -0.00023557, -1.0578e-05, 6.7819e-07),
    4: (0.0, 0.0040596, 0.0026348, -0.00027771, 0.0),
    11: (0.0, -0.015301, 0.0025565, 0.0, 0.0),
    12: (0.0, 0.0041738, -0.00076123, 0.00047045, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.331, 0.8, 1.773),  # 1
    (3.435, 2.103, None),
    (39.2, 0.7, 1.535),
    (2.305, 2.592, None),
    (INF, 1.897, 1.847),  # 5
    (-5.117, 0.624, None),
    (INF, 0.929, None),
    (12.9, 1.976, 1.883),
    (-2.2, 0.4, 1.923),
    (INF, 0.155, None),  # 10
    (15.366, 1.492, 1.535),
    (-2.786, 2.829, None),
    (INF, 0.4, 1.516),
    (INF, 0.066, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-4")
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
