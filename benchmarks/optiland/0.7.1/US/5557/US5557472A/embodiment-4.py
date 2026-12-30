"""Camera lens, 8 elements, 12.3 mm, f/0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.61  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.307e-05, -4.815e-07, -8.4666e-10, -3.6606e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.42, 6.86, 1.834),  # 1
    (166.09, 0.3, None),
    (31.253, 1.9, 1.56732),
    (13.785, 1.79, None),
    (21515.462, 2.13, 1.51742),  # 5
    (7.087, 4.34, None),
    (-5.881, 2.51, 1.84666),
    (-7.952, 3.25, None),
    (-42.846, 1.5, 1.84666),
    (16.143, 7.59, 1.741),  # 10
    (-18.975, 0.71, None),
    (14.937, 8.03, 1.48749),
    (-147.442, 3.47, None),
    (18.582, 4.75, 1.59015),
    (-37.278, 5.0, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, -0.006359, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5557472A/embodiment-4")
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
