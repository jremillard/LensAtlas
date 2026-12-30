"""Camera lens, 4 elements, 3.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.49333, -0.00044769, 0.0002408, -3.9695e-06, -1.0249e-06, 8.5239e-08),
    7: (-2.3478, 0.00043552, -4.0643e-05, 1.2147e-05, -1.1113e-06, 1.1718e-07),
    9: (-8.0636, -0.00088747, 9.9794e-05, -3.3162e-05, 5.035e-06, -2.6375e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.563, 1.17, 1.492),  # 1
    (3.343, 10.86, None),
    (INF, 1.0, 1.492),
    (INF, 3.6, None),
    (15.085, 1.5, 1.72916),  # 5
    (-11.553, 1.0, None),
    (9.247, 3.0, 1.492),
    (-3.2, 1.2, 1.583),
    (66.208, 1.0, None),
    (INF, 2.8, 1.51633),  # 10
    (INF, 3.86852, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-3")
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
