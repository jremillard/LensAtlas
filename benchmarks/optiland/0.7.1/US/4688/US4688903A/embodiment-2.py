"""Camera lens, 4 elements, 100 mm, f/3.5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (0.00642845, -5.21896e-05, -1.81529e-07, 5.42163e-10, 2.68108e-12, 3.32138e-15),
    8: (-1.02719, -0.000870551, -1.10836e-05, -4.78884e-08, 1.23991e-10, -3.18671e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.528, 10.9, 1.6968),  # 1
    (65.794, 3.53, None),
    (-89.479, 2.35, 1.567),
    (32.412, 3.85, None),
    (43.413, 5.0, 1.492),  # 5
    (-51.854, 20.85, None),
    (-17.04, 4.62, 1.567),
    (-21.063, 53.72754, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4688903A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
