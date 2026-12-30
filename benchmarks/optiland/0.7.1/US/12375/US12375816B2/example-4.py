"""Camera lens, 8 elements, 1.68 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 0.0001993, -1.433e-06, 8.854e-09, -3.173e-11, 5.492e-14, 0.0, 0.0),
    4: (0.0, -9.495e-06, -1.551e-05, 2.363e-07, -7.758e-10, 0.0, 0.0, 0.0),
    7: (0.0, -0.0003736, 9.804e-06, -7.118e-07, -5.323e-08, 0.0, 0.0, 0.0),
    15: (-1.777e-10, -0.002345, 8.789e-05, -8.009e-06, 2.916e-07, -4.676e-09, 3.446e-11, -9.581e-14),
    16: (-6.509, -0.002507, 0.0002378, -1.752e-05, 5.855e-07, -9.714e-09, 7.901e-11, -2.521e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (137.12, 1.0, 1.851),  # 1
    (8.22, 5.13, None),
    (14.98, 1.0, 1.583),
    (5.1, 2.55, None),
    (9.11, 0.8, 1.516),  # 5
    (3.97, 3.28, None),
    (-3.56, 0.71, 1.516),
    (-4.02, 1.93, None),
    (INF, 0.1, None),
    (9.23, 2.1, 1.673),  # 10
    (-13.9, 3.04, None),
    (8.45, 3.03, 1.703),
    (-4.26, 0.5, 1.923),
    (9.75, 0.2, None),
    (5.85, 3.79, 1.583),  # 15
    (-5.37, 2.1, None),
    (INF, 0.65, 1.516),
    (INF, 1.1, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12375816B2/example-4")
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
