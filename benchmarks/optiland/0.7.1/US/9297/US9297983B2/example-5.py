"""Camera lens, 7 elements, 22.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (1.25833, 8.0981e-05, 1.6611e-06, -3.8946e-08, 5.5366e-10, 0.0),
    11: (1.00576, 0.00020837, 6.3197e-07, 2.9157e-08, -4.2712e-10, 5.2455e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-21.91, 1.2, 1.6889),  # 1
    (21.954, 0.1, None),
    (13.854, 3.3, 1.883),
    (-16.8271, 0.8, 1.62004),
    (-119.228, 0.1, None),  # 5
    (INF, 3.78, None),
    (-235.358, 1.54, 1.883),
    (-20.874, 2.24, None),
    (-11.476, 0.8, 1.5927),
    (13.496, 4.41, 1.8514),  # 10
    (-12.514, 0.25, None),
    (-18.8618, 0.8, 1.7174),
    (43.3739, 13.46, None),
    (INF, 1.3, 1.5168),
    (INF, 0.467451, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9297983B2/example-5")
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
