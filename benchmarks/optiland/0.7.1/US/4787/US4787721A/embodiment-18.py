"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.3802e-06, -1.195e-09, 3.4612e-12, -3.5124e-15, 1.5744e-20),
    9: (0.0, 1.9462e-06, -7.4822e-09, 2.8865e-11, -4.5192e-14, 3.2909e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (48.275, 9.7, 1.7545),  # 1
    (116.897, 6.49, None),
    (-106.352, 6.0, 1.75),
    (231.932, 11.0, None),
    (82.002, 11.0, 1.713),  # 5
    (-106.198, 0.49, None),
    (659.748, 4.99, 1.4914),
    (335.649, 33.8, None),
    (-29.433, 5.61, 1.4914),
    (-68.6, 25.27163, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-18")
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
