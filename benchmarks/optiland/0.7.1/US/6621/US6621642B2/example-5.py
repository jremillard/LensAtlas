"""Zoom lens, 5 elements, 4 to 7.6 mm, f/2.33 to 3.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (9.395, 2.61, 1.655793),
    2: (3.158, 6.724, 1.659881),
    3: (0.8, 11.204, 1.665325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0028324, -0.00014462, 5.9416e-06, -1.2027e-07),
    3: (0.0, -0.00039633, 6.7696e-05, -3.9694e-06, 3.1518e-07),
    8: (0.0, 0.0033928, -5.397e-05, 0.00012971, -1.4008e-05),
    10: (0.0, 0.0024389, -0.00026132, 3.1874e-05, -1.6323e-06),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-9.955, 1.0, 1.522),  # 1
        (3.882, 1.783, None),
        (7.244, 1.223, 1.84506),
        (14.492, d4, None),
        (INF, 0.2, None),  # 5
        (4.804, 3.998, 1.7545),
        (-6.783, 1.301, 1.84506),
        (23.12, d8, None),
        (-93.799, 2.187, 1.522),
        (-7.186, 0.649, None),  # 10
        (INF, 2.0, 1.5168),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621642B2/example-5")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
