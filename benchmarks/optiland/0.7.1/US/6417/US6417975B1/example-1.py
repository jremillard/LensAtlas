"""Camera lens, 6 elements, 5.5 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0032598, -0.00053772, 4.0558e-05, -1.1829e-06),
    2: (0.0, 0.00023068, -0.00087711, -3.2225e-05, 0.0),
    6: (0.0, 0.00018957, 7.57251e-05, 1.5634e-05, 0.0),
    7: (0.0, 0.0033291, 9.1104e-05, 1.9074e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-14.466, 1.0, 1.5251),  # 1
    (2.869, 2.022, None),
    (8.079, 1.951, 1.7725),
    (-9.79, 2.694, None),
    (INF, 1.703, None),  # 5
    (-27.83, 1.99, 1.5251),
    (-4.334, 0.167, None),
    (-7.673, 0.75, 1.75),
    (9.263, 3.916, 1.7725),
    (-7.281, 1.72, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 2.686695, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417975B1/example-1")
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
