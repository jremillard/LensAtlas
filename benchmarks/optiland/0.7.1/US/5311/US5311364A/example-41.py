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
    1: (-0.01408, -8.16146e-07, 1.78859e-09, -7.72303e-12, -7.20514e-14),
    8: (9.57183, -1.51704e-06, 6.18854e-09, -6.50425e-12, -4.50413e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.439, 6.402, 1.72916),  # 1
    (103.29, 2.61, 1.78472),
    (40.272, 0.1, None),
    (13.621, 2.896, 1.84666),
    (9.76, 10.387, None),  # 5
    (-8.767, 2.553, 1.74077),
    (-11.83, 0.1, None),
    (-100.602, 1.0, 1.68893),
    (77.656, 5.77, 1.72916),
    (-19.629, 26.871, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.124546, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-41")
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
