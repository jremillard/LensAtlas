"""Small camera lens, 4 elements, 4.3 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-272100.0, -0.067464, 0.011364),
    2: (2.33, -0.0061688, 0.0057802),
    4: (6.1445, 0.046994, -0.020949),
    5: (0.0, -0.018079, -0.044733),
    6: (-0.8496, 0.31949, -0.12238),
    7: (-0.84248, 0.073059, 0.025423),
    8: (-11.014, -0.0014291, 0.0),
    9: (-0.0, 0.0011536, -0.00041752),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-271.81, 0.66, 1.5256),  # 1
    (-5.1, 0.05, None),
    (INF, 0.05, None),
    (3.28, 0.61, 1.5256),
    (-9.12, 0.99, None),  # 5
    (-0.57, 0.5, 1.5839),
    (-1.09, 0.05, None),
    (2.17, 2.0, 1.5256),
    (236.09, 1.55, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7009784B2/embodiment-1")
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
