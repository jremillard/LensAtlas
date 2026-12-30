"""Camera lens, 4 elements, 6.88 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.8592, 0.00509878, -0.000471739, 1.08829e-05, 8.21771e-08),
    2: (1.42457, 0.00400232, 0.000286865, -2.53512e-07, 6.94331e-09),
    9: (-1.025531, -0.00256371, -0.000188366, 4.7528e-06, -1.95777e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.822, 0.6, 1.56865),  # 1
    (3.5, 0.45, None),
    (INF, 1.082, None),
    (4.963, 1.925, 1.883),
    (-4.963, 0.431, None),  # 5
    (-3.5, 0.5, 1.76182),
    (5.822, 0.213, None),
    (35.772, 1.7, 1.56865),
    (-2.981, 6.679, None),
    (INF, 1.3, 1.5168),  # 10
    (INF, 0.008223419, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6762890B2/embodiment-4")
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
