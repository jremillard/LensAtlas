"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.016907, -1.58692e-06, -9.84751e-09, 2.59646e-10, -3.43233e-12),
    6: (-0.006914, -1.08449e-05, 1.26257e-07, -4.61022e-09, 4.68973e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.502, 5.596, 1.72916),  # 1
    (110.031, 1.996, 1.78472),
    (44.01, 0.1, None),
    (14.516, 3.33, 1.84666),
    (10.12, 9.89, None),  # 5
    (-9.913, 3.028, 1.74077),
    (-13.696, 0.1, None),
    (-133.748, 1.0, 1.68893),
    (77.29, 5.283, 1.72916),
    (-21.353, 27.806, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.109193, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-56")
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
