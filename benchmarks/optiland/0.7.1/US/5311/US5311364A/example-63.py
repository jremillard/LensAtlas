"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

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
    4: (-0.063935, -4.80398e-06, -1.37707e-08, 8.14848e-11, -3.20387e-12),
    8: (8.485037, -1.88648e-06, 1.4159e-08, -2.54793e-11, 6.45001e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.303, 7.106, 1.816),  # 1
    (122.733, 2.392, 1.80299),
    (39.214, 0.1, None),
    (16.083, 2.735, 1.847),
    (10.777, 10.107, None),  # 5
    (-9.982, 2.133, 1.847),
    (-13.304, 0.1, None),
    (-87.603, 1.724, 1.78277),
    (78.887, 5.146, 1.82981),
    (-20.508, 27.747, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.107964, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-63")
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
