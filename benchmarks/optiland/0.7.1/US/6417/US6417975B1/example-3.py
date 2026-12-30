"""Camera lens, 5 elements, 4.75 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0034597, -0.0002903, 1.3266e-05, -2.4941e-07),
    2: (0.0, 0.0026461, -0.00039182, -3.8071e-05, 0.0),
    6: (0.0, 0.00055997, 4.1246e-05, 2.2329e-05, 0.0),
    7: (0.0, 0.0038136, 0.00014206, 1.7258e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.753, 1.684, 1.5251),  # 1
    (3.061, 3.764, None),
    (8.337, 2.028, 1.7725),
    (-14.877, 2.368, None),
    (INF, 1.524, None),  # 5
    (-51.018, 1.858, 1.5251),
    (-5.136, 0.672, None),
    (-8.525, 0.75, 1.7985),
    (9.772, 3.775, 1.7725),
    (-6.594, 1.336, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 2.339973, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417975B1/example-3")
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
