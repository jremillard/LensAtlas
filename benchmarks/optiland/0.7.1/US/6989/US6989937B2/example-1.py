"""Cinema projection lens with an aspheric plate, 60 mm, F/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -9.3e-08, 2e-10, -3.5e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.0, 1.518726),  # 1
    (INF, 0.2, None),
    (52.802, 4.75, 1.758441),
    (358.253, 2.38, None),
    (38.971, 5.94, 1.758441),  # 5
    (624.295, 0.98, None),
    (-477.944, 9.25, 1.677654),
    (23.153, 7.7, None),
    (-28.314, 2.47, 1.677654),
    (82.687, 1.98, None),  # 10
    (-188.841, 5.47, 1.73235),
    (-37.095, 0.1, None),
    (63.875, 7.68, 1.73235),
    (-53.246, 35.71732, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989937B2/example-1")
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
