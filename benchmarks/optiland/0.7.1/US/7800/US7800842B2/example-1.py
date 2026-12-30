"""Camera lens, 3 elements, 3.84 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.1142, 0.041923, 0.00028557, 0.044064, -0.09372),
    2: (0.0, 0.0022458, 0.045677, -0.12494, 0.0030487),
    3: (-2.9771, -0.048174, 0.10974, 0.013026, -0.21438),
    4: (0.0, -0.28309, 0.51797, -0.32829, 0.078158),
    5: (-4.8469, -0.11737, 0.064383, -0.014339, 0.00077508),
    6: (-1.1269, -0.12645, 0.025148, -0.0011578, -0.0003593),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.52, 0.64, 1.5247),  # 1
    (13.44, 0.69, None),
    (-2.04, 0.5, 1.607),
    (73.03, 0.35, None),
    (1.238, 1.04, 1.5247),  # 5
    (1.781, 0.5, None),
    (INF, 0.5, 1.5168),
    (INF, 0.378, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7800842B2/example-1")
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
