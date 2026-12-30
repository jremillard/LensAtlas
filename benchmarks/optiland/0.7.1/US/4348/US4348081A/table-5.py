"""Projection lens for a television tube, 86.06 mm, F/0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -7.184e-07, -9.375e-12, -4.751e-14, -1.866e-18),
    4: (-5.183, -1.86e-07, -1.446e-11, 3.349e-15, 1.534e-18),
    5: (-1.0, 3.407e-07, 1.06e-10, 1.848e-14, 2.741e-18),
    7: (-5.599, -1.176e-05, 9.277e-09, -5.821e-12, 1.873e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (94.3, 12.55, 1.492),  # 1
    (7275.93, 43.0, None),
    (122.74, 27.09, 1.492),
    (-115.51, 0.2, None),
    (157.69, 9.54, 1.492),  # 5
    (1911.82, 36.74, None),
    (-37.44, 2.0, 1.492),
    (INF, 0.07, None),
    (INF, 9.0, 1.501),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348081A/table-5")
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
