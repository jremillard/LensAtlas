"""Wide-angle wafer lens, 1.63 mm f/3.2, 91 degrees, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.2092, -0.0276, -0.0135, 0.0158, -0.0046, -0.0002),
    4: (-0.1514, -0.0954, 0.1893, -0.9376, 3.04, 0.0),
    9: (0.9264, 0.7763, -4.2115, 60.7413, -227.4082, 0.0),
    10: (-18.9239, 0.0329, -0.204, -0.002, 0.0572, 0.0038),
    14: (190.8021, 0.1543, -0.2532, 0.0857, -0.013, -0.0035),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.517),  # 1
    (INF, 0.02, 1.511),
    (1.694, 1.157, None),
    (0.659, 0.256, 1.52),
    (INF, 0.0, None),  # 5
    (INF, 0.3, 1.517),
    (INF, 0.0, None),
    (INF, 0.147, 1.595),
    (1.83, 0.58, None),
    (2.033, 0.095, 1.511),  # 10
    (INF, 0.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.191, 1.511),
    (19.254, 0.541, None),
    (INF, 0.4, 1.517),  # 15
    (INF, 0.04, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8922913B2/table-2")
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
