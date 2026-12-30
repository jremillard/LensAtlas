"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    8: (-1.015, 1.12313e-06, -1.47737e-09, 3.3832e-12, -1.36332e-14),
    10: (-0.312, 1.08054e-06, 2.28588e-09, -4.77719e-13, 3.83726e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (38.633, 8.05, 1.788),  # 1
    (63.557, 6.3, None),
    (-147.618, 3.12, 1.69895),
    (72.567, 4.03, None),
    (INF, 5.58, None),  # 5
    (46.53, 3.5, 1.6668),
    (31.504, 18.2, 1.734),
    (-178.897, 17.93, None),
    (-25.459, 3.5, 1.52542),
    (-44.257, 46.509586, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6111703A/embodiment-10")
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
