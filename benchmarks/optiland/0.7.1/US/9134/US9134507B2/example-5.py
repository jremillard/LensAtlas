"""Camera lens, 7 elements, 18.34 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.4263, 0.000182031, 2.87806e-08, 1.09332e-07, -1.1934e-09),
    13: (-2.05587, 0.000176087, 3.91574e-06, 1.04887e-07, -4.66251e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-51.599, 0.8, 1.48749),  # 1
    (16.2, 1.62, None),
    (-20.195, 0.8, 1.74077),
    (-77.866, 0.2, None),
    (17.381, 2.39, 1.83481),  # 5
    (-14.223, 0.8, 1.76182),
    (-26.356, 1.51, None),
    (INF, 1.0, None),
    (13.693, 3.11, 1.83481),
    (-8.619, 0.8, 1.6727),  # 10
    (12.644, 2.02, None),
    (-12.12, 1.2, 1.8061),
    (-13.772, 12.28, None),
    (INF, 1.4, 1.5168),
    (INF, 0.497159, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134507B2/example-5")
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
