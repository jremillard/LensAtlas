"""Camera lens, 4 elements, 3.24 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.151822, 0.0540017, -0.0155531, 0.0, 0.0),
    5: (1.5087, -0.0164674, -0.0652002, 0.0606853, -0.0286821, 0.00211455),
    6: (-1.0, 0.151275, -0.146745, 0.0890555, -0.0282733, 0.00283729),
    7: (-0.695584, 0.133339, -0.028029, -0.00984134, 0.0101028, 0.0),
    8: (-9.74527, -0.0833799, 0.0181573, -0.0114746, 0.00367297, -0.000369999),
    9: (-3.64586, -0.0987783, 0.0355715, -0.0118544, 0.00230026, -0.000182793),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.8933, 0.83, 1.729),
    (INF, 0.291, None),
    (-8.4027, 0.35, 1.583),
    (3.0523, 0.117, None),  # 5
    (100.0, 1.275, 1.544),
    (-1.03978, 0.07, None),
    (1.34265, 0.396, 1.583),
    (0.70556, 0.45, None),
    (INF, 0.3, 1.517),  # 10
    (INF, 0.4, None),
    (INF, 0.4, 1.517),
    (INF, 0.349, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692877B2/embodiment-3")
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
