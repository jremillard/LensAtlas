"""Camera lens, 10 elements, 55.598 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.445e-07, 1.5845e-09, -2.041e-12, 2.8871e-15),
    3: (0.0, -4.8613e-06, -1.0716e-08, 7.9582e-12, -2.8519e-14),
    13: (0.0, -2.7516e-07, -7.9712e-10, -5.0797e-12, 9.8257e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (37.8923, 13.4115, 1.801),  # 1
    (33.7638, 1.0069, None),
    (34.6422, 3.5918, 1.7725),
    (55.5433, 3.604, None),
    (-186.6792, 2.2, 1.65446),  # 5
    (36.5777, 1.3487, None),
    (51.7512, 1.5, 1.80349),
    (25.4513, 9.1286, 1.741),
    (-699.6302, 2.0349, None),
    (INF, 1.5375, None),  # 10
    (57.2625, 2.2, 1.60562),
    (51.4242, 8.299, 1.7865),
    (-53.5147, 0.1, None),
    (-89.5098, 6.2876, 1.62045),
    (77.9014, 2.449, None),  # 15
    (260.1861, 4.6745, 1.7725),
    (-83.4404, 17.4151, None),
    (-23.1373, 2.2, 1.48749),
    (-107.5731, 7.008199, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-12")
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
