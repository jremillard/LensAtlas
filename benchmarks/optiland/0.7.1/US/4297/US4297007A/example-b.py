"""Camera lens, 5 elements, 16.8402 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (-1.0, 1.03845e-05, 1.3987e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (254.334899, 1.016, 1.4917),  # 1
    (254.0, 17.78, None),
    (INF, 2.3114, None),
    (15.5956, 3.2004, 1.6911),
    (-31.623, 3.3782, None),  # 5
    (-11.43, 1.016, 1.7508),
    (12.192, 0.5842, None),
    (-51.27498, 2.54, 1.6111),
    (-14.6177, 0.127, None),
    (15.2146, 3.2512, 1.6111),  # 10
    (-14.13256, 11.6586, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4297007A/example-b")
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
