"""Camera lens, 6 elements, 10 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.37226, -0.00014252, 1.9507e-05, -2.1007e-06, 7.4254e-08),
    11: (-225.57, 0.00018293, -2.6743e-08, -1.5786e-09, -6.9053e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.774, 1.27, 1.58313),  # 1
    (4.237, 0.72, None),
    (6.031, 2.38, 1.883),
    (17.869, 2.38, None),
    (INF, 1.01, None),  # 5
    (INF, 0.68, None),
    (-4.673, 0.7, 1.92286),
    (-23.842, 3.02, 1.883),
    (-6.165, 0.13, None),
    (11.685, 2.75, 1.7433),  # 10
    (-60.196, 2.54, None),
    (INF, 2.8, 1.51633),
    (INF, 4.418023, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6865031B2/embodiment-4")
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
