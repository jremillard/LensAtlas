"""Miniature camera lens, 2 elements, 4.274 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.051641, -0.013979, -0.0043725, -0.061434),
    3: (0.0, -0.0042042, -0.058122, 0.037522, -0.012698),
    4: (0.1558, -0.10226, -0.19605, 0.15709, -0.019263),
    5: (13.231, -0.090442, -0.0045273, 0.013523, -0.0018311),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, None),  # 1
    (5.395, 1.606, 1.53275),
    (-1.857, 1.397, None),
    (-1.568, 0.605, 1.53275),
    (-12.154, 0.3, None),  # 5
    (INF, 0.5, 1.55898),
    (INF, 0.7140232, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
