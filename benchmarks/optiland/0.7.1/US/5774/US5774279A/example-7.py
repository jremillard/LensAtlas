"""Camera lens, 4 elements, 2.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.541803, -0.00231976, -0.00168963, -0.000209324, -2.72664e-06, 1.96406e-06),
    8: (-2.34704, -0.00112696, 0.000588883, -0.000302865, 7.08062e-05, -5.49401e-05),
    10: (-8.0636, 0.00234304, 0.00106366, -0.000618838, 0.000154472, -1.25627e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-78.663, 1.0, 1.492),  # 1
    (3.282, 3.24, None),
    (INF, 2.0, 1.514),
    (INF, 1.0, 1.492),
    (INF, 4.51, None),  # 5
    (5.278, 0.9, 1.72916),
    (-26.156, 0.6, None),
    (8.38, 2.4, 1.492),
    (-2.677, 0.9, 1.583),
    (-26.229, 1.0, None),  # 10
    (INF, 0.8, 1.51633),
    (INF, 2.378762, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-7")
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
