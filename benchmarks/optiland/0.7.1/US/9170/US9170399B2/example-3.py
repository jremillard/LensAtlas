"""Camera lens, 5 elements, 28.775 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, -2.28842467e-05, -0.00022404235, -2.78103185e-05, 2.07187001e-06, -3.29891731e-06, 1.58262768e-06, -4.14992777e-07, 3.08397746e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.3942, 0.81, 1.72825),  # 1
    (7.0008, 4.0, 1.882997),
    (29.9374, 2.49, None),
    (INF, 4.08, None),
    (-8.3879, 3.5, 1.80348),  # 5
    (-7.3035, 1.7, None),
    (-8.0, 0.85, 1.784723),
    (-22.1257, 2.73, None),
    (41.4637, 4.6, 1.834807),
    (-60.5743, 2.49, None),  # 10
    (INF, 2.8, 1.55),
    (INF, 6.437393, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9170399B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
