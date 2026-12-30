"""Camera lens, 11 elements, 100 mm, f/1.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.718e-08, 3.568e-11, -6.291e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (211.97, 10.24, 1.62299),  # 1
    (-757.79, 0.21, None),
    (97.03, 8.42, 1.6968),
    (338.97, 0.21, None),
    (53.01, 14.03, 1.744),  # 5
    (168.36, 2.1, 1.78472),
    (43.02, 9.82, None),
    (301.89, 2.1, 1.5725),
    (50.4, 9.12, None),
    (-66.22, 2.1, 1.53172),  # 10
    (126.27, 7.02, 1.7495),
    (-120.13, 21.74, None),
    (-46.66, 2.1, 1.80518),
    (-1122.45, 10.52, 1.804),
    (-65.15, 0.28, None),  # 15
    (-636.65, 5.33, 1.804),
    (-87.56, 0.28, None),
    (93.72, 7.02, 1.6968),
    (-1674.7, 53.758748, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-2")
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
