"""Camera lens, 8 elements, 1 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    9: (-1.0, -0.8665382),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.87, 0.065, 1.575),  # 1
    (0.961, 0.295, None),
    (1.495, 0.084, 1.509),
    (0.92, 0.365, None),
    (1.341, 0.39, 1.713),  # 5
    (-2.047, 0.001, None),
    (0.805, 0.24, 1.713),
    (0.825, 0.24, None),
    (-6.005, 0.065, 1.509),
    (1.41, 0.1, None),  # 10
    (-1.508, 0.06, 1.847),
    (0.92, 0.24, 1.788),
    (-0.979, 0.01, None),
    (25.4, 0.095, 1.788),
    (-1.68068, 0.99105, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3915558A/example-6")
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
