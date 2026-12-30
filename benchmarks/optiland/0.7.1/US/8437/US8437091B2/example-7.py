"""Wide-angle lens, 3 elements, 0.51 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.025  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-9.45206, -0.70223, 0.77159, 0.113029, -0.381998),
    2: (-1.28545, 8.08617, -31.4909, -440.284, 4007.65),
    3: (-1.2588, 5.17142, -46.8939, 654.191, -3460.8),
    4: (21.8526, 0.309484, 272.861, -18335.2, 330927.0),
    6: (0.0299134, -0.614536, -15.5264, 192.275, -660.085),
    7: (-4.67339, -4.76195, 39.6035, -199.969, 385.623),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.90291, 0.3, 1.592),  # 1
    (0.17641, 0.252, None),
    (0.3601, 0.353, 1.634),
    (2.36968, 0.036, None),
    (INF, 0.15, None),  # 5
    (1.34341, 0.48, 1.514),
    (-0.43001, 0.2, None),
    (INF, 0.3, 1.517),
    (INF, 0.227, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8437091B2/example-7")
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
