"""Infrared lens, 3 elements, 1.264 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.14591, -0.14983, 1.4038, -29.628, 229.43, -806.46, 1012.2),
    4: (8645.3, -0.25141, 4.8007, -69.229, 454.91, -1354.1, 1433.0),
    5: (-0.50418, 2.165, -3.7831, -34.353, 494.18, -1670.0, 1843.3),
    6: (-1.4998, -0.32878, 3.5347, -30.133, 146.09, -261.2, 144.85),
    7: (-10.282, 1.8526, -13.143, 58.273, -167.68, 261.12, -179.38),
    8: (-5.4983, -0.08368, 1.1134, -6.4602, 13.145, -20.481, 15.542),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.003, None),  # 1
    (INF, -0.003, None),
    (0.956, 0.479, 1.535),
    (-56.134, 0.258, None),
    (-0.453, 0.221, 1.6272),  # 5
    (-0.499, 0.03, None),
    (0.669, 0.274, 1.6272),
    (0.752, 0.367, None),
    (INF, 0.21, 1.517),
    (INF, 0.144, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10007096B2/embodiment-2")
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
