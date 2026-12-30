"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (100.776415, 2.83045e-08, 6.46495e-11, 9.12131e-15, 6.86409e-18),
    16: (-2000.0, 3.8023e-07, 4.47362e-11, 3.44526e-14, 4.32562e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (208.10985, 18.0, 1.6968),  # 1
    (760.71289, 0.2, None),
    (193.5054, 5.0, 1.61293),
    (59.27085, 21.03, None),
    (342.67312, 4.0, 1.63854),  # 5
    (70.22761, 95.0, None),
    (334.13001, 14.0, 1.69894),
    (-110.66841, 3.3, None),
    (INF, 54.88, None),
    (-61.04168, 11.64, 1.84666),  # 10
    (158.38334, 26.0, 1.6968),
    (-60.4816, 0.2, None),
    (128.04196, 23.0, 1.62299),
    (-141.07358, 0.2, None),
    (-517.11596, 3.0, 1.49154),  # 15
    (-1346.4762, 20.0, None),
    (INF, 70.0, 1.49154),
    (INF, 1.0, 1.5168),
    (INF, 16.34647, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-13")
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
