"""Miniature camera lens, 3 elements, 4.95 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.970328, 0.0151053, 0.00273046, 9.9866e-06, -4.76089e-05),
    2: (2.682678, -0.00701473, -0.00121862, -0.00155074, 0.000944552),
    4: (-1.50085, -0.000697111, -0.184489, 0.185819, -0.0996023),
    5: (-4.182068, -0.0966697, 0.0140262, 0.0091299, -0.002391),
    6: (-25.85705, -0.0256731, 0.00547766, -0.000440708, 4.74186e-06),
    7: (-2.26e+27, -0.014238, -0.0021053, 0.000523609, -3.25722e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.98177, 1.077541, 1.58313),  # 1
    (5.29359, 0.40946, None),
    (INF, 0.837823, None),
    (-1.11735, 0.59787, 1.82114),
    (-1.88183, 0.1, None),  # 5
    (3.59525, 1.395897, 1.76802),
    (-182.862, 1.978676, None),
    (INF, 0.3, 1.56883),
    (INF, 0.01897897, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7423817B2/embodiment-2")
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
