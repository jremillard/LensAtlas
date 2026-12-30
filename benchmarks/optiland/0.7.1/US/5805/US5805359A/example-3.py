"""Camera lens, 8 elements, 28.25 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.8662e-05, -9.0746e-08, 4.2961e-11, -1.3627e-12),
    13: (0.0209, -5.209e-05, 1.0416e-06, -1.034e-08, 4.5398e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (50.5055, 2.0, 1.52249),  # 1
    (19.9011, 13.269, None),
    (29.1262, 2.5, 1.7725),
    (19.5699, 0.699, None),
    (20.9244, 5.818, 1.7725),  # 5
    (-17.4414, 0.83, 1.58267),
    (69.1493, 2.95, None),
    (INF, 2.932, None),
    (-109.8322, 2.0, 1.62364),
    (32.772, 5.945, 1.744),  # 10
    (-10.2665, 2.7, 1.80518),
    (-21.9703, 13.056, None),
    (-12.6035, 1.65, 1.48749),
    (-27.3282, 9.888926, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-3")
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
