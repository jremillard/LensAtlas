"""Lithography lens with mirrors, 157 nm, NA 0.75, table 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1571  # um
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 34.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -1.48017e-08, 4.4707e-13, 5.03629e-19, -2.32159e-21, 2.32819e-25, -7.64889e-30),
    26: (0.0, 1.14541e-08, 5.14029e-13, -6.58251e-18, 1.91605e-21, 6.83757e-26, 0.0),
    28: (0.0, -1.01414e-08, 1.10548e-13, 1.86983e-17, -1.70111e-21, 2.16455e-26, 0.0),
    31: (0.0, 6.73083e-09, 1.50516e-13, 7.22292e-18, 6.30701e-23, -5.06831e-26, 1.26917e-30),
    37: (0.0, 2.13702e-08, -2.56444e-13, 8.55972e-18, -4.04743e-21, 3.09335e-25, -1.69687e-29),
    40: (0.0, 2.47745e-08, -1.43625e-12, 1.49412e-16, -1.03761e-20, 4.40576e-25, 0.0),
    41: (0.0, -2.33481e-09, -1.14992e-12, 7.87872e-17, -8.17596e-21, 1.90478e-25, 0.0),
    44: (0.0, -3.22326e-08, 8.19328e-12, 3.16811e-16, 3.70077e-20, 5.52969e-26, 0.0),
    48: (0.0, 3.64257e-08, 1.393e-11, -1.41126e-14, 6.77942e-18, -7.80604e-22, -1.96532e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (276.26597, 35.0, 1.55971),  # 1
    (1021.75438, 95.0, None),
    (INF, 423.855836, None),
    (INF, 0.0, None),
    (372.37592, 22.0, 1.55971),  # 5
    (668.85257, 37.501319, None),
    (-230.2774, 13.0, 1.55971),
    (-2918.43592, 38.09368, None),
    (-184.07315, 14.0, 1.55971),
    (-413.16131, 19.545452, None),  # 10
    (INF, 1e-05, "mirror"),
    (248.15084, 19.545452, "mirror"),
    (413.16131, 14.0, 1.55971),
    (184.07315, 38.09368, None),
    (2918.43592, 13.0, 1.55971),  # 15
    (230.2774, 37.501319, None),
    (-668.85257, 22.0, 1.55971),
    (-372.37592, 0.0, None),
    (INF, 405.855836, None),
    (INF, 27.0, None),  # 20
    (INF, 10.680479, None),
    (INF, 60.0, None),
    (INF, 0.0, None),
    (434.25844, 35.0, 1.55971),
    (-397.82211, 175.0, None),  # 25
    (-156.64549, 20.0, 1.55971),
    (-245.97649, 1.0, None),
    (461.2313, 40.0, 1.55971),
    (4028.48297, 10.220682, None),
    (421.79876, 35.000041, 1.55971),  # 30
    (1133.21969, 323.036498, None),
    (195.44558, 14.999813, 1.55971),
    (143.55672, 24.205075, None),
    (263.40415, 39.902984, 1.55971),
    (-1526.30319, 3.439634, None),  # 35
    (167.78607, 29.120237, 1.55971),
    (403.43077, 13.299521, None),
    (INF, 29.339697, None),
    (-259.64858, 30.669679, 1.55971),
    (-231.31755, 1.374343, None),  # 40
    (365.96245, 51.763916, 1.55971),
    (-578.98949, 1.5, None),
    (134.74918, 36.384686, 1.55971),
    (163.80998, 0.5, None),
    (105.20708, 35.374148, 1.55971),  # 45
    (2493.20162, 1.0, None),
    (357.29743, 36.324916, 1.55971),
    (-759.96556, 12.069863, None),  # 48
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-8")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
