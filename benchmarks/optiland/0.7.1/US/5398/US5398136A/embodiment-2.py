"""Camera lens, 5 elements, 24.3 mm, f/3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.10246, 0.00070434, 2.0842e-05, -3.6425e-10, 1.6022e-08, -7.4142e-13),
    9: (1.4876, -8.4444e-06, -5.0966e-06, 8.1658e-08, -2.7333e-09, 5.944e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-32.334, 1.0, 1.75),  # 1
    (33.696, 1.5, None),
    (7.872, 3.2, 1.8042),
    (99.501, 0.8, None),
    (38.123, 1.2, 1.7552),  # 5
    (15.792, 1.0, None),
    (INF, 2.5, None),
    (95.042, 2.7, 1.5834),
    (-12.5, 4.2, None),
    (-7.246, 1.8, 1.75),  # 10
    (-23.669, 8.774315, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398136A/embodiment-2")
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
