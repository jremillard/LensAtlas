"""Infrared lens, 4 elements, 5.152 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.041677, -0.0044462, 0.00036939, -0.00027547, -0.0007093, 0.00040972),
    3: (-11.787, 0.017241, -0.012258, 0.0014958, 0.0064545, -0.0036931),
    5: (-73.391, -0.014376, -0.054798, 0.0098825, 0.036441, -0.021053),
    6: (-13.302, -0.027514, -0.012222, 0.013654, -0.0079882, 0.014253),
    7: (-16.471, -0.081916, 0.0022476, -0.019998, 0.0093137, -0.0089328),
    8: (-0.8331, 0.07377, -0.033017, 0.011462, -0.0019769, 4.5253e-06),
    9: (-14.832, -0.017799, 0.0057906, 0.00039734, -0.00032079, 3.1683e-05),
    10: (4.638, -0.050973, 0.0087924, -0.00174, 0.00017056, -7.3552e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (1.629, 0.94, 1.5364),
    (3.798, 0.212, None),
    (INF, 0.202, None),
    (5.467, 0.397, 1.6291),  # 5
    (4.624, 0.739, None),
    (-3.342, 0.673, 1.6291),
    (-1.682, 0.423, None),
    (-2.547, 0.398, 1.5364),
    (6.097, 1.04, None),  # 10
    (INF, 0.3, 1.51),
    (INF, 0.075, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10228542B2/embodiment-4")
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
