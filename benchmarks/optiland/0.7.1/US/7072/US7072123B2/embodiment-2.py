"""Camera lens, 3 elements, 100 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (0.0, -8.1934e-05, -1.2208e-06, -1.4862e-08, 2.6308e-11, -3.7054e-14),
    3: (0.0, 0.0, -6.4467e-06, -2.9551e-09, 6.9281e-12, -7.1618e-15),
    4: (-0.939, 0.0, -5.2026e-06, 2.8839e-08, -2.023e-11, 5.9253e-15),
    5: (-6.627, 0.0, -9.9438e-06, 1.3874e-08, -5.5565e-12, 8.2118e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 7.04, None),  # 1
    (102.557, 25.34, 1.53039),
    (-54.191, 16.05, None),
    (-19.06, 25.62, 1.58364),
    (-37.325, 2.82, None),  # 5
    (126.252, 44.77, 1.713),
    (INF, 18.0, None),
    (INF, 14.13, 1.54212),
    (INF, 26.00159, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7072123B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
