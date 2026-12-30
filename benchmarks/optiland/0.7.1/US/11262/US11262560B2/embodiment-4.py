"""Infrared lens with four plastic lenses, 4 elements, 2.13 mm, f/1.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.74145, -0.072115, 0.2227, -0.5016, 0.46216, -0.99356, 0.56477),
    4: (-110.74, -0.029276, -0.0097072, -0.87895, 1.6117, -1.226, 0.34157),
    5: (-0.71821, 0.37014, -0.073933, -0.44861, 1.5997, -1.6123, 0.56958),
    6: (-0.56275, 0.39031, -0.027197, -0.40306, 1.5759, -1.7099, 0.43946),
    7: (-0.3125, 0.22553, -0.13135, -0.128, 1.9634, -1.5821, -0.13424),
    8: (-1.4231, -0.006272, 0.27855, -0.076786, 0.51479, -0.72367, 1.0561),
    9: (-25.179, -0.041288, -0.12482, 0.35445, -0.80165, 0.6176, -0.12742),
    10: (-10.258, -0.053132, -0.05918, -0.032862, 0.051548, -0.031539, 0.0049598),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (INF, -0.05, None),
    (1.326, 0.628, 1.6153),
    (-19.307, 0.095, None),
    (-1.416, 0.324, 1.6153),  # 5
    (-1.513, 0.192, None),
    (-1.062, 0.271, 1.6153),
    (-0.965, 0.033, None),
    (1.692, 0.319, 1.6153),
    (1.22, 0.468, None),  # 10
    (INF, 0.21, 1.51),
    (INF, 0.45, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11262560B2/embodiment-4")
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
