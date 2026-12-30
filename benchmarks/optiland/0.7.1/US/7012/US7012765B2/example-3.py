"""Camera lens, 4 elements, 4.62 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (77.4968, -0.0543603, -0.0103748, -0.0395053, 0.0, 0.0),
    2: (0.151227, 0.0114048, 9.90814e-05, 0.00132594, 0.0, 0.0),
    3: (-0.602209, 0.0567399, 0.00607239, 0.00595071, 0.0, 0.0),
    6: (-3.28843, -0.0494607, 0.0189462, -0.00461869, 0.00073429, -5.24586e-05),
    7: (-4.50902, -0.0296054, 0.00499689, -0.00104125, 0.000125386, -1.19113e-05),
    8: (-5.75256, -0.0227327, 0.00233017, -0.000135574, -1.68679e-05, 1.56179e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.249, 1.4, 1.525),  # 1
    (-1.533, 0.56, None),
    (-1.071, 0.7, 1.583),
    (-8.63, 0.18, None),
    (-8.63, 1.4, 1.525),  # 5
    (-1.475, 0.15, None),
    (2.999, 0.75, 1.583),
    (1.747, 1.03, None),
    (INF, 0.47, 1.5488),
    (INF, 0.2, None),  # 10
    (INF, 0.3, 1.51633),
    (INF, 0.6954323, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012765B2/example-3")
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
