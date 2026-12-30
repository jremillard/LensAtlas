"""Wide-angle lens for a digital camera that crops the picture, 6.2 mm, f/2, 84 degrees, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00355841, -8.15535e-05, 9.58815e-06, -1.80551e-07),
    2: (0.0, -0.0157568, 0.000238799, 2.99959e-05, -3.11617e-06),
    3: (0.0, -0.00409647, -0.000569021, 3.14238e-05, 1.53696e-07),
    4: (0.0, -0.000590371, -0.000513317, 3.31641e-05, -1.11499e-06),
    9: (0.0, -0.00356593, 0.000422577, -6.52306e-05, -1.20078e-06),
    10: (0.0, -0.0248066, 0.00254331, -0.000245458, 9.3949e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.489, 5.0, 1.493),  # 1
    (3.369, 2.09, None),
    (6.139, 1.259, 1.53048),
    (-9.886, 2.121, None),
    (INF, 1.533, None),  # 5
    (5.529, 1.398, 1.7545),
    (-8.944, 1.0, 1.7985),
    (12.53, 2.032, None),
    (4.794, 1.966, 1.493),
    (5.264, 0.8, None),  # 10
    (INF, 0.3, 1.5168),
    (INF, 0.5, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867933B2/example-3")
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
