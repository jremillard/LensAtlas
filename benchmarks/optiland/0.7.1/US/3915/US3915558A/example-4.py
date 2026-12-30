"""Camera lens, 9 elements, 1 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-1.0, -0.6992761, -0.003370715, -0.0006551471, -0.0001426178),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.65, 0.067, 1.626),  # 1
    (0.79, 0.136, None),
    (1.237, 0.09, 1.459),
    (0.891, 0.4705, None),
    (1.164, 0.537, 1.742),  # 5
    (-0.738, 0.061, 1.773),
    (-1.771, 0.0025, None),
    (0.827, 0.1045, 1.73),
    (1.015, 0.183, None),
    (-3.625, 0.0525, 1.492),  # 10
    (0.832, 0.183, None),
    (-1.216, 0.035, 1.847),
    (1.04, 0.2145, 1.787),
    (-1.04, 0.002, None),
    (3.735, 0.097, 1.788),  # 15
    (-1.7114, 0.9863, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3915558A/example-4")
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
