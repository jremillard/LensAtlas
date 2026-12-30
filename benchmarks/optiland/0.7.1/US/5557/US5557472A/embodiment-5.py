"""Camera lens, 8 elements, 12.3 mm, f/0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -8.5653e-06, -1.7691e-07, 1.769e-09, -1.7354e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.706, 3.76, 1.847),  # 1
    (80.543, 0.1, None),
    (35.124, 2.25, 1.4875),
    (7.7, 3.23, None),
    (-52.624, 3.34, 1.847),  # 5
    (-16.644, 1.26, None),
    (-10.517, 1.5, 1.83337),
    (-46.334, 4.34, None),
    (-24.549, 1.5, 1.847),
    (20.449, 8.72, 1.804),  # 10
    (-17.571, 0.1, None),
    (24.372, 7.49, 1.63569),
    (-38.638, 0.11, None),
    (18.969, 6.49, 1.6691),
    (39.925, 5.73, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, -0.009616768, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5557472A/embodiment-5")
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
