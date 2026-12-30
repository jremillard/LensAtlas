"""Miniature camera lens, 4 elements, 2.084 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.02957, -0.11548, 0.479491, -0.74092),
    5: (-448.302, -0.06618, 0.023534, 0.810364),
    6: (-13.8888, -0.10074, -0.8416, 0.102912),
    9: (-9.05891, 0.094994, -0.48042, 0.195362),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1538, None),  # 1
    (0.9969, 0.25, 1.4431),
    (INF, 0.6, 1.474),
    (INF, 0.13, 1.4821),
    (4.1189, 0.3807, None),  # 5
    (0.9739, 0.1193, 1.4431),
    (INF, 0.4, 1.474),
    (INF, 0.12, 1.4431),
    (0.9356, 0.6128, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7457053B2/table-5")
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
