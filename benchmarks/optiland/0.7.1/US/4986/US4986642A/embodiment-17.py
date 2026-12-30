"""Endoscope objective, 16 elements, 1 mm, f/4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.049679, 0.0052268, -6.3762e-05, 0.0),
    29: (0.0, 0.0, 0.00056168, 0.00076142, -0.00016854),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.4937, 1.8061),  # 1
    (1.5629, 1.1256, None),
    (-8.5863, 0.1802, 1.883),
    (4.5944, 0.4995, None),
    (11.7043, 0.5609, 1.72),  # 5
    (-6.6151, 0.275, None),
    (-4.1044, 0.3246, 1.883),
    (3.4956, 1.0251, 1.64769),
    (-3.0565, 0.4506, None),
    (-5.0551, 0.4573, 1.883),  # 10
    (1.7793, 0.7863, 1.61293),
    (-7.3603, 0.0724, None),
    (4.0732, 0.8412, 1.51742),
    (-1.2464, 0.2909, 1.883),
    (-1.7144, 0.3487, None),  # 15
    (INF, 0.2796, None),
    (-1.6877, 0.2167, 1.7725),
    (-2.8333, 0.983, 1.6727),
    (-8.267, 0.5844, None),
    (-3.0761, 0.9385, 1.56384),  # 20
    (-2.2304, 0.1372, None),
    (INF, 0.3429, 1.51633),
    (INF, 0.823, None),
    (10.524, 0.9602, 1.53256),
    (-2.4623, 0.3429, 1.84666),  # 25
    (-4.1276, 0.0686, None),
    (4.8381, 1.0837, 1.72916),
    (-4.8381, 0.3429, 1.72825),
    (4.2672, 1.0151, None),
    (INF, 1.7627, 1.54869),  # 30
    (INF, 1.0288, 1.51633),
    (INF, 5.2936, 1.695),
    (INF, 0.0014, None),
    (INF, 0.7421, 1.695),
    (INF, 0.0011, None),  # 35
    (INF, 0.3429, 1.51633),
    (INF, -0.1517516, None),  # 37
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-17")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
