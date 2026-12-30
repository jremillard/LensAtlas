"""Wide-angle lens, 14 elements, 1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.691642, -0.0464563, -0.0607658, 0.00797044, -0.0622218),
    24: (3.01727, -0.025557, 0.00740902, -0.00158247, -0.0777952),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.589, 0.14, 1.59282),  # 1
    (1.836, 0.63, None),
    (2.053, 0.14, 1.497),
    (1.444, 0.85, None),
    (2.497, 0.14, 1.43875),  # 5
    (0.705, 0.92, None),
    (-13.566, 0.35, 1.92286),
    (3.318, 0.28, None),
    (4.072, 0.35, 1.91082),
    (-19.119, 0.07, None),  # 10
    (2.58, 0.14, 1.801),
    (0.919, 0.44, 1.72047),
    (-3.91, 0.05, None),
    (-2.255, 0.35, 1.618),
    (0.748, 0.36, 1.65412),  # 15
    (-3.186, 0.55, None),
    (3.859, 0.17, 1.834),
    (1.185, 0.01, None),
    (1.206, 0.34, 1.497),
    (-0.617, 0.14, 1.834),  # 20
    (-66.074, 0.01, None),
    (5.536, 0.36, 1.497),
    (-0.885, 0.01, None),
    (-2.103, 0.19, 1.71736),
    (-1.534, 2.84, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462440B2/example-4")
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
