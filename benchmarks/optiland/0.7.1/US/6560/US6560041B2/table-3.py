"""Wide-angle projection lens for a mirror chip, 11.25 mm, F/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.429735, 1.883753e-06, -3.060454e-09, 2.69152e-12, -1.704096e-15),
    2: (-1.097959, -5.144892e-07, -8.354796e-09, -3.030524e-12, 8.085546e-15),
    12: (-6006.527896, -9.250468e-05, 5.790455e-07, -1.088606e-08, 6.718634e-11),
    20: (1.170151, 5.679944e-06, 8.160707e-09, 8.28354e-12, 1.159747e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (60.605, 5.0, 1.490901),  # 1
    (24.903, 6.5, None),
    (43.695, 2.0, 1.62041),
    (19.327, 15.35, None),
    (-36.121, 2.0, 1.744),  # 5
    (31.698, 4.52, None),
    (135.746, 5.1, 1.84666),
    (-64.108, 0.5, None),
    (31.252, 7.97, 1.65412),
    (-194.4, 26.06, None),  # 10
    (INF, 7.0, None),
    (-273.905, 0.1, 1.5202),
    (-280.909, 4.66, 1.497),
    (-12.338, 0.5, None),
    (-12.754, 2.0, 1.7552),  # 15
    (23.486, 6.87, 1.497),
    (-25.81, 0.5, None),
    (-78.468, 6.04, 1.497),
    (-21.737, 0.1, 1.5202),
    (-24.296, 0.5, None),  # 20
    (470.507, 5.93, 1.84666),
    (-36.23, 5.0, None),
    (INF, 27.0, 1.5168),
    (INF, 4.5, None),
    (INF, 2.75, 1.472),  # 25
    (INF, 1.55, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6560041B2/table-3")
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
