"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.1711e-06, 1.2121e-10, -2.2464e-14, 2.5658e-17, 3.065e-22),
    9: (0.0, 5.9441e-07, 1.7729e-10, 6.0961e-12, -1.1356e-14, 1.447e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (47.339, 11.58, 1.7425),  # 1
    (146.403, 5.23, None),
    (-112.544, 5.03, 1.75),
    (145.638, 6.64, None),
    (235.226, 4.53, 1.4914),  # 5
    (320.894, 3.52, None),
    (103.224, 9.86, 1.713),
    (-91.231, 34.03, None),
    (-29.329, 4.53, 1.4914),
    (-72.044, 28.11879, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-7")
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
