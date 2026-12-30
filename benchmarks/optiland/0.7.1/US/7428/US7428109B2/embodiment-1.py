"""Miniature camera lens, 2 elements, 1.63 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-10.12644, -1.2725, -6.0458, -5.6798, -909.44),
    3: (0.09111, 0.0032697, -1.075, 0.98043, 27.51),
    4: (-0.78552, -1.245, 14.365, 46.084, -136.56),
    5: (-0.99276, -0.4569, 1.9558, 9.1589, -15.864),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.08, None),  # 1
    (4.6122, 0.6, 1.53),
    (-0.5233, 0.38, None),
    (-0.2688, 0.3, 1.61),
    (-0.4582, 0.7, None),  # 5
    (INF, 0.21, 1.52),
    (INF, 0.1, None),
    (INF, 0.000103, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7428109B2/embodiment-1")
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
