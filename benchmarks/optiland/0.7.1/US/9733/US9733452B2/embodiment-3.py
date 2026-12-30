"""Miniature camera lens, 3 elements, 1.311 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (1.7206, -0.74912, 3.0527, -154.57, 2213.6, -18019.0, 55048.0),
    4: (-0.10243, -0.37511, -5.9026, -2.8241, 497.21, -2755.0, 4178.5),
    5: (-2.3651, -3.705, 2.8943, 236.47, -1194.4, 1490.2, 921.68),
    6: (-4.8653, -2.79, 12.612, -29.967, 199.81, -707.22, 804.47),
    7: (-0.22993, -2.0212, 0.85377, 11.985, -65.153, 129.59, -98.792),
    8: (-0.59393, -0.59987, 0.21012, -0.38023, 0.37351, -0.02375, -0.2224),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, -0.001, None),
    (1.424, 0.547, 1.544),
    (-0.69, 0.203, None),
    (-0.257, 0.236, 1.651),  # 5
    (-0.463, 0.03, None),
    (0.701, 0.345, 1.544),
    (1.091, 0.12, None),
    (INF, 0.145, 1.517),
    (INF, 0.13, None),  # 10
    (INF, 0.4, 1.517),
    (INF, 0.045, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9733452B2/embodiment-3")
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
