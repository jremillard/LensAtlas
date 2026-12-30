"""Camera lens, 13 elements, 10.377 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-75.07691, 4.5764e-06, 2.15349e-12, -7.14138e-13, 3.70308e-16),
    2: (-1.01734, -4.89142e-06, 1.3694e-08, -1.45652e-11, 4.28218e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (88.734, 3.8, 1.49015),  # 1
    (32.175, 21.641, None),
    (-192.835, 2.0, 1.62041),
    (24.846, 68.0, None),
    (70.074, 3.0, 1.80609),  # 5
    (423.73, 1.8, None),
    (-59.297, 2.0, 1.6968),
    (42.668, 5.5, 1.64769),
    (-285.827, 6.0, None),
    (36.773, 3.5, 1.62004),  # 10
    (128.435, 3.5, None),
    (INF, 15.946, None),
    (83.795, 2.0, 1.834),
    (36.728, 1.5, None),
    (82.024, 4.3, 1.497),  # 15
    (-76.736, 0.3, None),
    (46.611, 7.2, 1.497),
    (-25.532, 2.0, 1.80609),
    (111.738, 0.8, None),
    (210.224, 4.3, 1.497),  # 20
    (-138.279, 0.3, None),
    (59.664, 7.0, 1.497),
    (-58.356, 31.0, None),
    (65.0, 5.0, 1.834),
    (INF, 16.41, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7390098B2/table-3")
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
