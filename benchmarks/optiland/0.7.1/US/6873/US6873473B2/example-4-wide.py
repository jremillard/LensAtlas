"""Two-lens camera lens, wide angle position, f = 28.8 mm, F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, -0.00105809, 0.000426807, -8.80093e-05, -6.89681e-06, 3.68912e-06, -3.95997e-07, 1.42e-08),
    5: (0.0, 0.000333729, -0.000216354, 6.98542e-05, -1.15044e-05, 9.57627e-07, -3.98302e-08, 6.65202e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.2817, 2.4831, 1.5187),  # 1
    (18.7, 0.3, None),
    (INF, 2.4529, None),
    (-8.0303224978, 1.6785, 1.49354),
    (-7.0125543657, 25.32, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6873473B2/example-4-wide")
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
out["bf"] = None  # this program cannot calculate it
out["lens_1_f"] = None  # this program cannot calculate it
out["lens_2_f"] = None  # this program cannot calculate it
print(json.dumps(out))
