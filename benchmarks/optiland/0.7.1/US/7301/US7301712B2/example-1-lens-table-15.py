"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-27.8001, -0.17921, 0.28337, -1.0853, 0.89415),
    3: (-2.9582, -0.1412, 0.0027136, -0.0038084, -0.014846),
    4: (0.0, 0.033297, -0.034902, 0.018527, -0.0020576),
    5: (-4.8798, -0.018292, 0.040871, -0.02415, 0.005424),
    6: (0.0, -0.071823, 0.026857, -0.0041832, -0.00045583),
    7: (-35.0647, -0.043006, 0.016318, -0.001538, -0.00041595),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-6.6854, 1.3215, 1.52542),
    (-0.7303, 0.1459, None),
    (-30.012, 0.6, 1.58423),
    (0.7826, 0.6381, None),  # 5
    (3.0717, 1.1734, 1.52542),
    (-3.9927, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.2812, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-1-lens-table-15")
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
