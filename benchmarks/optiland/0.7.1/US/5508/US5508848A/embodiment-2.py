"""Camera lens, 2 elements, 18 mm, f/11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.53, 6.21e-05, -2.6e-06, -1.98e-08, 3.58e-10),
    2: (-0.9034, 0.00152, -0.000135, 5.42e-06, -1.03e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.0, 1.0, 1.5168),  # 1
    (6.0, 5.0, None),
    (4.5, 2.8, 1.5168),
    (16.0, 1.3, None),
    (INF, 17.97153, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5508848A/embodiment-2")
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
out["r2_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
