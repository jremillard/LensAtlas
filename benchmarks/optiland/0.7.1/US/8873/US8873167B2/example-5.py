"""Wide-angle camera lens without ghost images, f/2.2, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0065098, -0.00034732, -4.8067e-05, 2.9498e-06),
    4: (0.0, 0.0015674, 0.0026953, -0.0011724, 0.0),
    11: (0.0, -0.026439, 0.0048247, 0.0, 0.0),
    12: (0.0, 0.0036362, 0.00019682, 0.00079842, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.913, 1.0, 1.729),  # 1
    (3.252, 2.082, None),
    (30.0, 0.7, 1.535),
    (2.348, 1.499, None),
    (25.0, 2.97, 1.923),  # 5
    (-9.293, 0.836, None),
    (INF, 0.725, None),
    (5.456, 2.314, 1.883),
    (-2.3, 0.5, 1.923),
    (-59.562, 0.186, None),  # 10
    (INF, 1.32, 1.535),
    (-2.572, 2.242, None),
    (INF, 0.55, 1.516),
    (INF, 0.075, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-5")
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
