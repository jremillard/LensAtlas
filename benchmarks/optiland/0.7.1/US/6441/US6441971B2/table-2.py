"""Compact digital camera lens, one glass and two plastic lenses, f = 4.2 mm, f/2.5, front lens of C-ZLAF2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.055969229, -0.016164047, 0.034963476, -0.021598842),
    5: (-22.34914, 0.0, 0.0, 0.0, 0.0),
    6: (-5.091541, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.011453885, -0.0023845294, 0.00033512568, -5.3608643e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -2.73584e-05, None),  # 1
    (2.058406, 0.7793137, 1.80279),
    (2.883771, 0.7532283, None),
    (3.696814, 0.6999906, 1.4917),
    (2.186806, 0.4870961, None),  # 5
    (1.645422, 1.198582, 1.4917),
    (3.544696, 0.3318456, None),
    (INF, 0.55, 1.5168),
    (INF, 0.5, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6441971B2/table-2")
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
