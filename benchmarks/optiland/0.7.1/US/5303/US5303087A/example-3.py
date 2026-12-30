"""Camera lens, 7 elements, 92.7 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.445e-06, 2.324e-09, -3.611e-12, 2.252e-15),
    5: (0.0, 5.658e-06, 2.678e-09, -5.922e-12, 2.697e-15),
    6: (0.0, -2.923e-07, 7.218e-09, -1.465e-11, -2.667e-14),
    7: (0.0, 4.681e-07, 6.221e-09, -1.444e-11, -1.708e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (71.15, 5.37, 1.79191),  # 1
    (119.83, 4.0, 1.69979),
    (34.72, 9.88, None),
    (134.42, 4.0, 1.49375),
    (145.3, 57.75, None),  # 5
    (1913.49, 3.0, 1.49375),
    (-664.75, 35.46, None),
    (-85.98, 5.0, 1.81265),
    (-1914.43, 0.61, None),
    (-419.57, 5.84, 1.69979),  # 10
    (-62.3, 0.2, None),
    (-7065.46, 5.41, 1.69979),
    (-91.27, 182.130883, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303087A/example-3")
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
