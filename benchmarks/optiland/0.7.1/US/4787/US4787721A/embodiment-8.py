"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.1491e-06, -4.6729e-10, 6.3229e-13, -5.3817e-16, 8.1621e-20),
    10: (0.0, -8.1366e-08, -6.1156e-10, -2.2577e-13, 2.3718e-16, -1.5867e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (47.598, 11.5, 1.7425),  # 1
    (135.131, 5.2, None),
    (-108.794, 4.99, 1.75),
    (191.408, 5.99, None),
    (267.312, 4.5, 1.4914),  # 5
    (244.433, 3.48, None),
    (104.98, 9.8, 1.713),
    (-86.967, 33.81, None),
    (-29.74, 4.5, 1.4914),
    (-71.413, 29.23922, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-8")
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
