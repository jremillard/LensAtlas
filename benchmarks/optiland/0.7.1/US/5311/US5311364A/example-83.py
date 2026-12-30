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
    7: (-0.019076, 8.002e-06, -6.17111e-08, 9.31325e-11, -1.3831e-12),
    8: (11.504993, -1.5066e-06, -1.663e-08, -1.15246e-10, 9.6347e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.151, 5.999, 1.72916),  # 1
    (122.201, 2.059, 1.78472),
    (43.545, 0.1, None),
    (13.125, 3.038, 1.84666),
    (9.516, 10.276, None),  # 5
    (-10.185, 3.109, 1.74077),
    (-14.788, 0.1, None),
    (-117.284, 1.0, 1.68893),
    (90.416, 5.773, 1.72916),
    (-19.473, 29.285, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.006856556, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-83")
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
