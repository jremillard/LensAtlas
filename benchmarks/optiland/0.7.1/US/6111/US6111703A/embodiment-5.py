"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.694, 1.29742e-06, -3.5351e-10, 2.54276e-12, -1.09681e-14),
    10: (-0.027, 1.6211e-06, 2.29451e-09, -6.79066e-13, 6.04537e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (36.19, 8.32, 1.788),  # 1
    (47.859, 6.07, None),
    (-119.337, 3.09, 1.69895),
    (128.568, 3.66, None),
    (INF, 2.43, None),  # 5
    (67.971, 4.17, 1.62588),
    (27.105, 19.92, 1.816),
    (-244.292, 15.38, None),
    (-24.671, 4.59, 1.52542),
    (-36.848, 51.126511, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6111703A/embodiment-5")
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
