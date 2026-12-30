"""Near-infrared lens, 4 elements, 3.9999 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00389, -0.324, 0.165),
    3: (0.0, -0.182, 0.305, 0.0),
    4: (0.0, -0.429, 1.03, 0.0),
    5: (0.0, -0.664, 0.464, 0.0),
    6: (0.0, -2.18, 5.19, 0.0),
    7: (0.0, -3.57, 8.84, 0.0),
    8: (0.0, -6.9, -8.21, 0.0),
    9: (0.0, -4.59, 15.3, -26.5),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.317, None),  # 1
    (1.09, 0.586, 1.6175),
    (-10.1, 0.05, None),
    (1.69, 0.315, 1.6175),
    (1.15, 0.382, None),  # 5
    (169.0, 0.24, 1.6175),
    (0.716, 0.278, None),
    (-1.45, 0.24, 1.6175),
    (18.9, 0.1, None),
    (INF, 0.21, 1.5085),  # 10
    (INF, 0.3, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-8")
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
