"""Camera lens, 10 elements, 28.25 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.271e-06, -4.8022e-08, 4.0963e-10, -1.2681e-12),
    5: (0.0, -3.2015e-05, -1.6426e-07, 5.6575e-10, -5.2037e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (41.3997, 3.2, 1.617),  # 1
    (14.7518, 7.344, None),
    (21.6666, 7.11, 1.6668),
    (35.1779, 3.117, None),
    (40.7851, 4.192, 1.795),  # 5
    (-18.7082, 1.2, 1.62045),
    (10.2699, 3.974, 1.497),
    (62.8082, 0.808, None),
    (INF, 0.583, None),
    (-212.1168, 1.5, 1.58313),  # 10
    (14.33, 4.556, 1.741),
    (-19.3044, 0.15, None),
    (-67.0967, 1.0, 1.6727),
    (52.4027, 1.982, 1.7725),
    (-304.9685, 14.384, None),  # 15
    (-11.5442, 1.2, 1.6583),
    (-18.3544, 9.749316, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-5")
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
