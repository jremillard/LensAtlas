"""Camera lens, 6 elements, 4.07 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.209, -0.013, 0.0, -0.029, 0.005, 0.017),
    2: (0.0, -0.16, 0.378, -0.622, 0.533, -0.223),
    3: (0.0, -0.288, 0.607, -0.814, 0.62, -0.191),
    4: (0.567, -0.208, 0.386, -0.436, 0.251, -0.022),
    5: (-6.264, -0.087, 0.064, -0.071, -0.032, 0.0),
    6: (1.931, -0.081, -0.007, 0.018, -0.03, 0.0),
    7: (0.0, -0.068, -0.002, -0.162, 0.375, -0.254),
    8: (0.0, -0.004, -0.001, -0.09, 0.137, -0.05),
    9: (-5.285, 0.011, -0.008, -0.013, 0.047, -0.044),
    10: (-5.84, -0.066, 0.045, 0.01, -0.009, -0.004),
    11: (-6.322, -0.18, 0.082, -0.021, 0.003, 0.0),
    12: (-4.217, -0.079, 0.026, -0.006, 0.001, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5876, 0.546, 1.546),  # 1
    (28.2697, 0.1, None),
    (3.2326, 0.282, 1.639),
    (1.6274, 0.305, None),
    (7.0777, 0.28, 1.546),  # 5
    (4.5532, 0.12, None),
    (12.4861, 0.463, 1.546),
    (-3.8661, 0.32, None),
    (-1.1565, 0.36, 1.641),
    (-1.483, 0.102, None),  # 10
    (2.4612, 1.029, 1.546),
    (1.7573, 0.223, None),
    (INF, 0.3, 1.519),
    (INF, 0.573, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9429736B2/embodiment-4")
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
