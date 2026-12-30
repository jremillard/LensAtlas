"""Camera lens, 9 elements, 28.24 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.3864, 3.1056e-06, -1.8594e-08, 9.1239e-11, -1.9778e-13),
    7: (0.0, 1.2792e-06, -5.2811e-08, 5.684e-10, -2.4022e-12),
    16: (0.5704, -2.7588e-05, 2.2412e-07, -3.5098e-09, 1.4958e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (67.0467, 1.85, 1.60717),  # 1
    (22.8105, 6.695, None),
    (128.5307, 1.3, 1.497),
    (26.7744, 2.025, None),
    (29.0729, 5.227, 1.801),  # 5
    (4926.3414, 10.616, None),
    (28.5297, 4.687, 1.80518),
    (11.2876, 7.334, 1.603),
    (300.5721, 1.0, None),
    (INF, 1.55, None),  # 10
    (-45.7434, 1.943, 1.54041),
    (15.6189, 4.014, 1.7725),
    (-144.5286, 0.221, None),
    (80.4465, 2.496, 1.795),
    (-44.4001, 12.595, None),  # 15
    (-14.5662, 1.65, 1.62045),
    (-39.6495, 9.833515, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-10")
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
