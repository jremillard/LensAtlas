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
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.12923, -0.026271, -0.076282, 0.0),
    3: (-2.6868, -0.15367, 0.050013, -0.045494, 0.0),
    4: (-18.33, 0.08048, -0.008995, 0.00078434, 0.0),
    5: (-4.2745, 0.027143, 0.014933, 0.00013242, 0.0),
    6: (-34.8663, 0.032814, -0.044307, 0.023091, -0.0059202),
    7: (7.2292, 0.013056, 0.0023976, -0.0012672, -8.5404e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.12, None),  # 1
    (-2.6726, 0.9687, 1.49241),
    (-0.9138, 0.1, None),
    (2.8532, 0.8, 1.58423),
    (0.9461, 0.68, None),  # 5
    (3.3561, 1.2969, 1.49241),
    (-5.5439, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.1749, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-1-lens-table-21")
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
