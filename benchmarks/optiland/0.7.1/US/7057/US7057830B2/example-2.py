"""Cinema projection lens 47.5 mm F/1.7, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.01508e-08, 5.65724e-10, -2.23813e-12, 3.30861e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-784.753, 3.5, 1.5168),  # 1
    (37.095, 16.09, None),
    (1219.347, 10.16, 1.72916),
    (-73.026, 6.0, None),
    (INF, 11.797, None),  # 5
    (35.655, 21.73, 1.6405),
    (-66.489, 4.056, None),
    (-42.288, 2.0, 1.5927),
    (28.976, 6.48, None),
    (-142.587, 2.0, 1.80809),  # 10
    (85.779, 2.16, None),
    (352.026, 7.57, 1.6405),
    (-52.233, 0.1, None),
    (65.539, 8.3, 1.755),
    (-81.787, 40.002, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7057830B2/example-2")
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
