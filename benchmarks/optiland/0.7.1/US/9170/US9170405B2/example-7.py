"""Camera lens, 6 elements, 27.528 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (0.0, 0.00343159624, -0.0043301607, 0.00100695747, 0.000712287743, -0.000671643625, 0.00019776854, -2.20744279e-05, 1.57514841e-07),
    8: (0.0, 0.00201761949, -0.00115851947, -0.000178716067, 0.000327636597, -9.25782074e-05, -1.15243055e-07, 3.48341041e-06, -4.01597833e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.375, 0.76, 1.761821),  # 1
    (14.7943, 2.1, 1.882997),
    (-27.7403, 0.2, None),
    (-23.1648, 1.0, 1.690893),
    (68.6073, 1.67, None),  # 5
    (INF, 4.0, None),
    (-7.6231, 3.3, 1.6779),
    (-6.0071, 4.57, None),
    (-9.0209, 0.85, 1.805181),
    (-21.2163, 3.63, None),  # 10
    (30.1303, 3.7, 1.882997),
    (97.8046, 1.67, None),
    (INF, 2.8, 1.55),
    (INF, 7.398339, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9170405B2/example-7")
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
