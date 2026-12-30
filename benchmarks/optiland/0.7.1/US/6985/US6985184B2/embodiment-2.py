"""Camera lens, 5 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.9583, 4.2589, -0.013839, 29.167, -49.631),
    4: (-1.7064, 2.6072, 0.14847, -140.01, 74.866),
    8: (-4.8076, 0.98739, -14.064, -11.646, 16.638),
    9: (-4.023, 2.6965, -21.772, 19.202, 79.036),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3172, 0.347, 1.92286),  # 1
    (1.3758, 0.3019, None),
    (-0.5444, 0.2384, 1.50848),
    (-0.5631, 0.2293, None),
    (INF, 0.2293, None),  # 5
    (-1.9866, 0.5191, 1.6516),
    (-0.535, 0.0306, None),
    (1.0153, 0.1834, 1.50848),
    (0.8369, 0.5564, None),
    (INF, 0.1987, 1.5168),  # 10
    (-4.5861, 0.000968, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985184B2/embodiment-2")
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
