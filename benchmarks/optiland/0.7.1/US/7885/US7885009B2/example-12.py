"""Projection lens, 5 elements, 7.9 mm, f/2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.0, 0.030065, -0.021308, 0.010388, -0.0010298, -0.00075941, 0.00025798, -2.3945e-05, -2.0983e-06, 3.8468e-07, -2.9431e-08, 8.1667e-08, -2.7393e-08, 2.5079e-09, -1.2707e-30, -1.2679e-33, -3.707e-27, -4.5932e-29, -4.5932e-31),
    2: (-1.0, 0.033509, -0.023026, 0.011119, -0.0011464, -0.00042879, 0.00045694, -0.00022118, -6.4569e-06, 2.008e-05, 1.2501e-06, -1.7752e-06, 1.9987e-07, 5.4854e-29, 1.4228e-32, -6.0386e-25, -4.5932e-27, -4.5932e-29, -4.5932e-31),
    10: (-1.0, 0.00099995, -0.0015633, 0.00060436, -0.0001551, 5.9293e-06, 3.4696e-06, -7.4904e-09, -1.3559e-07, 6.2793e-09, 1.9028e-09, -1.6003e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, 0.00032641, -0.000818, 0.00011126, -2.9772e-05, 3.6189e-06, -3.8343e-07, 1.5346e-08, 4.5822e-08, -1.2373e-08, 8.6853e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (675.607, 0.75, 1.8061),  # 1
    (6.876, 6.041, None),
    (INF, 2.449, None),
    (27.382, 1.707, 1.8),
    (-12.745, 0.5, None),  # 5
    (INF, 5.833, None),
    (-52.038, 0.75, 1.8467),
    (7.231, 4.51, 1.497),
    (-8.522, 3.122, None),
    (19.968, 3.093, 1.7432),  # 10
    (-136.899, 2.549, None),
    (INF, 11.5, 1.9037),
    (INF, 2.1, 1.5168),
    (INF, 0.0004429439, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
