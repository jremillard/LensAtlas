"""Miniature camera lens, 4 elements, 2.874 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0348, 0.00323, 0.138, 0.0516, -2.95, 0.349, 44.5),
    4: (2.87, 0.191, -0.0883, 3.15, -4.04, -6.85, -0.751),
    5: (-5.52, -0.206, 0.0179, 0.00126, -0.0512, -0.0394, 0.0547),
    8: (3.91, -0.0939, -0.0338, 0.00985, 9.67e-05, -0.00365, 0.00051),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.879, 0.256, 1.5071),  # 1
    (INF, 0.309, 1.4874),
    (INF, 0.074, 1.5071),
    (1.416, 0.784, None),
    (3.214, 0.098, 1.5071),  # 5
    (INF, 0.5, 1.8337),
    (INF, 0.206, 1.5071),
    (4.295, 0.953, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7841785B2/example-8")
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
