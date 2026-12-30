"""Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.8641e-05, 8.6364e-08, -4.3924e-10, 1.05e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.129, 1.5, 1.7725),  # 1
    (14.011, 5.65, None),
    (-62.988, 1.3, 1.56873),
    (33.22, 1.37, None),
    (149.53, 4.34, 1.84666),  # 5
    (-24.658, 0.1, None),
    (13.545, 4.7, 1.84666),
    (7.461, 16.95, None),
    (-50.944, 6.14, 1.7432),
    (-15.982, 0.1, None),  # 10
    (62.553, 1.5, 1.84666),
    (12.817, 9.03, 1.7725),
    (-58.213, 0.1, None),
    (14.475, 7.17, 1.6516),
    (108.754, 4.55, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, 0.003476189, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513045A/table-2")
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
