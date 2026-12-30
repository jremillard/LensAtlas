"""Camera lens, 4 elements, 3.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.62145, -0.00040641, 0.00022739, -3.5578e-06, -7.2144e-07, 5.4253e-08),
    5: (-0.0020346, -0.00070998, -0.00013081, -7.8953e-06, -1.1741e-06, 1.4371e-07),
    6: (0.0041792, -0.00061737, -0.00015287, -1.9911e-05, 3.0156e-06, -1.6189e-07),
    7: (-2.3307, 0.0010641, -0.00017249, 1.1845e-05, 7.6619e-07, 1.7202e-08),
    9: (-8.0635, 0.00058566, 2.2153e-05, -2.7496e-05, 5.1637e-06, -2.8897e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.447, 1.17, 1.492),  # 1
    (3.314, 11.01, None),
    (INF, 1.0, 1.492),
    (INF, 3.6, None),
    (14.908, 1.5, 1.72916),  # 5
    (-11.452, 1.0, None),
    (9.066, 3.0, 1.492),
    (-3.2, 1.2, 1.583),
    (47.563, 1.0, None),
    (INF, 2.8, 1.51633),  # 10
    (INF, 3.72144, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-4")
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
