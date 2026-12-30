"""Projection television lens with gap for a mirror, 41.01 mm F/4.5, embodiment 12. Optiland 0.7.1.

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
    15: (102.380758, 3.49514e-08, 7.60766e-11, 1.02687e-14, 9.26386e-18),
    16: (-2000.0, 4.03383e-07, 5.5904e-11, 4.61159e-14, 5.54591e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (218.4884, 17.0, 1.6968),  # 1
    (1028.03053, 0.1, None),
    (196.0458, 5.0, 1.61293),
    (57.99843, 21.5, None),
    (425.30204, 4.0, 1.63854),  # 5
    (68.23706, 95.0, None),
    (240.48781, 14.0, 1.69894),
    (-121.43348, 3.31, None),
    (INF, 60.91, None),
    (-56.74421, 3.91, 1.84666),  # 10
    (192.38945, 26.0, 1.6968),
    (-57.8563, 0.1, None),
    (120.39684, 23.0, 1.62299),
    (-141.16501, 0.1, None),
    (-510.31629, 3.0, 1.49154),  # 15
    (-1065.78653, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.39123, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-12")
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
