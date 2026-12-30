"""Miniature camera lens, 3 elements, 5.15 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-16.8678, 0.0, -0.16491, 0.0, 0.0027121, 0.0, 0.0050444, 0.0, 0.0010549),
    4: (-1.8145, 0.0, -0.01948, 0.0, -0.044776, 0.0, 0.0026526, 0.0, 0.0029618),
    5: (-1.3226, -0.064377, 0.043582, -0.08804, -0.0045759, 0.022064, -8.0373e-05, 0.001278, -0.0015703),
    6: (-1.8302, -0.064513, -0.1828, 0.1316, -0.01612, -0.018403, 0.0081821, -0.0010329, -1.814e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.3394, 1.4, 1.6583),  # 1
    (13.5166, 1.1, None),
    (-2.3308, 1.3, 1.50869),
    (-1.023, 0.1, None),
    (27.3563, 0.7, 1.50869),  # 5
    (1.5147, 1.82, None),
    (INF, 0.8, 1.5168),
    (INF, 0.002301, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7099092B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
