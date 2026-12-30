"""Miniature camera lens, 3 elements, 3.61 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.6226, -0.13996, -0.0094869, -0.012856, 9.5261e-05),
    4: (-0.07456, -0.029794, 0.022019, -0.0090574, 0.0026547),
    5: (-5.9375, 0.018519, -0.019904, 0.0035493, -0.00090872),
    6: (-2.6449, -0.02598, 0.00095365, -0.0026259, 0.00034476),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.3062, 1.3, 1.84666),  # 1
    (INF, 0.85, None),
    (-1.2582, 1.1, 1.4902),
    (-1.45, 0.1, None),
    (1.7601, 1.05, 1.4902),  # 5
    (2.1392, 1.33, None),
    (INF, 0.5, 1.5168),
    (INF, 0.004685, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6804067B2/embodiment-2")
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
