"""Miniature camera lens, 3 elements, 4.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (12.9338, -0.0823872, 0.0336772, -0.395698, 0.380852),
    3: (-4.5344, -0.280582, 0.245983, -0.220601, 0.0717222),
    4: (-1.97915, -0.080182, 0.189678, -0.190093, 0.0822586),
    5: (-3.10803, 0.0189307, 0.0303647, -0.0132239, 0.00218279),
    6: (-6.07102, 0.00439684, -0.000321877, 5.72298e-05, -3.06716e-06),
    7: (-22.5246, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (4.571, 1.3, 1.6097),
    (-1.184, 0.34, None),
    (-0.781, 1.0, 1.6932),
    (-5.067, 0.7, None),  # 5
    (2.229, 1.45, 1.6097),
    (8.238, 0.5, None),
    (INF, 0.75, 1.51633),
    (INF, 0.898431, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-5")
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
