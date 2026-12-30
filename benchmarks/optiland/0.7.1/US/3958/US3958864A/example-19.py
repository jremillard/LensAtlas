"""Camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    12: (-1.0, -0.1428147),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.0, 0.07105, 1.713),  # 1
    (0.871, 0.4668, None),
    (-3.496, 0.56105, 1.736),
    (-2.2585, 0.1048, None),
    (0.8707, 0.0638, 1.7883),  # 5
    (0.6334, 0.3235, None),
    (1.1119, 0.29585, 1.744),
    (-0.8265, 0.39045, 1.5403),
    (16.158, 0.1462, None),
    (-1.1119, 0.2413, 1.905),  # 10
    (2.4908, 0.034, None),
    (25.097, 0.1032, 1.7883),
    (-1.1825, 0.002, None),
    (-7.071, 0.11455, 1.7883),
    (-1.1209, 1.3448, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-19")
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
