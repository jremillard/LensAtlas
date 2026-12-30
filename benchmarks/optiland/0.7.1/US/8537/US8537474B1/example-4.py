"""Miniature camera lens, 3 elements, 3.16 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.8517, 0.096082, 0.062655, -1.131, 3.0852, -5.5378, 0.0),
    3: (-1.0, -0.11647, -0.40598, 0.85929, -3.4641, 2.1337, 0.0),
    4: (-1.5418, -0.19539, -0.059598, 2.2186, -10.184, 16.985, -9.8944),
    5: (0.77351, -0.089776, 0.42295, 0.19645, -0.81994, 0.92953, -0.19445),
    6: (-3.8058, -0.39833, 0.28295, -0.10447, -0.0083496, 0.010978, 0.00017882),
    7: (-4.2581, -0.25586, 0.15345, -0.069775, 0.011522, 0.00097546, -0.00062546),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.105, None),  # 1
    (1.17, 0.435, 1.544),
    (30.769, 0.435, None),
    (-1.186, 0.566, 1.65),
    (-2.063, 0.508, None),  # 5
    (1.378, 0.501, 1.53),
    (1.143, 0.5, None),
    (INF, 0.2, 1.517),
    (INF, 0.461, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8537474B1/example-4")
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
