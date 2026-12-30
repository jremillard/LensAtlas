"""Camera lens, 4 elements, 3.59 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.7802, -0.14974, -0.01159, -0.013037, 8.8731e-05),
    4: (-0.06596, -0.032637, 0.024875, -0.0087377, 0.0024213),
    5: (-4.1139, 0.040233, -0.014737, 0.0034665, -0.00039192),
    6: (-0.82795, -0.023273, 0.00013381, 0.0009871, -0.00023275),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.3062, 1.3, 1.68893),  # 1
    (INF, 0.85, None),
    (-1.254, 1.1, 1.4902),
    (-1.45, 0.1, None),
    (1.5033, 1.05, 1.4902),  # 5
    (1.8025, 1.56, None),
    (INF, 0.5, 1.5168),
    (INF, -0.004610766, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6804067B2/embodiment-1")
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
