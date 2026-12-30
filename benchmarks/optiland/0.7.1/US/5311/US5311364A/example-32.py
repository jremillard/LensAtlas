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
    1: (-0.00308, -1.88489e-07, 9.68848e-10, -2.08042e-12, -9.80886e-14),
    5: (0.003736, 1.21199e-06, 3.73261e-09, -4.5212e-10, -2.89756e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.404, 6.418, 1.72916),  # 1
    (97.014, 2.487, 1.78472),
    (37.756, 0.1, None),
    (13.491, 2.794, 1.84666),
    (9.893, 10.256, None),  # 5
    (-8.383, 2.421, 1.74077),
    (-11.014, 0.1, None),
    (-95.95, 1.0, 1.68893),
    (70.025, 5.603, 1.72916),
    (-20.192, 27.369, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.142919, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-32")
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
