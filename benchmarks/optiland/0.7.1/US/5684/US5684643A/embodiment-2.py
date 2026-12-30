"""Camera lens, 8 elements, 4.05 mm, f/0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -3.6676e-05, 2.1269e-07, -8.294e-11, -4.3867e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.654, 1.3, 1.7432),  # 1
    (12.212, 6.3, None),
    (-138.233, 1.2, 1.6968),
    (21.395, 4.36, None),
    (71.089, 4.18, 1.84666),  # 5
    (-22.431, 3.87, None),
    (13.561, 2.5, 1.84666),
    (7.058, 6.66, None),
    (INF, 9.11, None),
    (-91.388, 4.25, 1.788),  # 10
    (-16.007, 0.1, None),
    (44.135, 1.2, 1.84666),
    (10.068, 8.12, 1.7725),
    (-54.315, 0.1, None),
    (14.481, 5.12, 1.66625),  # 15
    (-186.107, 3.68, None),
    (INF, 5.7, 1.49782),
    (INF, 0.002404635, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684643A/embodiment-2")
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
