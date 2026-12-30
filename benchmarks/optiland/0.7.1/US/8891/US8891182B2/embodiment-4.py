"""Camera lens, 5 elements, 5.086 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.00094083, 4.6752e-06, -6.2921e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.4431, 1.045, 1.620409),  # 1
    (4.3436, 5.1573, None),
    (-19.0046, 3.0, 1.870422),
    (-7.7741, 1.7743, None),
    (INF, 2.0, None),  # 5
    (5.9023, 3.0, 1.785897),
    (-5.303, 1.0209, 1.846663),
    (5.3373, 2.7886, None),
    (15.4371, 1.6291, 1.8061),
    (-9.0678, 2.5587, None),  # 10
    (INF, 2.69, 1.516798),
    (INF, 0.6803, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8891182B2/embodiment-4")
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
