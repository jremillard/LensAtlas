"""Camera lens, 3 elements, 4.1 mm, f/4. Optiland 0.7.1.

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
    4: (-1.862382, 0.0078392, -0.19869, 0.34182, -0.17043),
    5: (-1.40173, -0.0023979, 0.0069879, 0.00083591, 0.0028728),
    6: (-2.749003, -0.055564, 0.014401, -0.0049223, 0.00084089),
    7: (-0.8341986, -0.03113, -0.0023049, 0.00057665, -3.4849e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (1.893, 1.12, 1.48749),
    (-4.187, 0.41, None),
    (-0.981, 1.17, 1.50914),
    (-2.397, 0.13, None),  # 5
    (2.114, 1.5, 1.50914),
    (3.019, 0.45, None),
    (INF, 0.3, 1.51633),
    (INF, 0.2, None),
    (INF, 0.3, 1.51633),  # 10
    (INF, 0.3675757, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035024B2/embodiment-1")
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
