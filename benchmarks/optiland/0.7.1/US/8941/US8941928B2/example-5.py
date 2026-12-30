"""Miniature camera lens, 6 elements, 4.56 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.4858283, -0.04542022, 0.2227971, -0.463777, 0.5362708, -0.2999838, 0.1018924, -0.07059193, 0.03877648),
    3: (0.0, -0.003552389, -0.0269095, 0.06413825, -0.01071136, -0.01948448, -0.004498803, 0.009999419, -0.002039262),
    4: (-6.651141, 0.03241612, -0.2892348, 0.6548667, -0.9679633, 0.9575763, -0.6083143, 0.2124178, -0.03759785),
    5: (-20.86467, 0.05366396, -0.08288844, 0.5649746, -1.232282, 1.360768, -0.7932216, 0.2126767, -0.01497397),
    6: (1.873981, 0.03060458, -0.1018024, -0.08112926, 0.5452568, -0.8077608, 0.5281818, -0.1250287, 0.0006825983),
    7: (0.0, -0.1865238, 0.9113655, -2.694372, 4.791181, -5.592787, 4.240654, -1.923964, 0.3997009),
    8: (5.933568, -0.01928485, 0.03339912, 0.05935725, -0.3327654, 0.4184911, -0.2199863, 0.03049038, 0.003917494),
    9: (-11.88132, 0.2861973, -0.3904652, -0.08384052, 0.2813597, -0.1287938, 0.04636963, -0.02281636, 0.004729575),
    10: (-38.58622, 0.3330488, -0.2102184, -0.2372912, 0.1298247, 0.05859805, -0.03079854, -0.004494786, 0.002391999),
    11: (-51.00001, 0.2009924, -0.1192349, -0.1256311, 0.0576691, 0.02528992, -0.01046181, -0.001588111, 0.0006353772),
    12: (0.0, 0.1715498, -0.4826053, 0.2630428, -0.004335033, -0.04357778, 0.02099193, -0.005140682, 0.0005434476),
    13: (-7.184508, 0.05195024, -0.2309797, 0.1959186, -0.06795436, 0.001223607, 0.006476056, -0.001909037, 0.0001793178),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.169, None),  # 1
    (1.881, 0.69, 1.53391),
    (16.9436, 0.101, None),
    (5.126, 0.35, 1.63351),
    (2.2211, 0.292, None),  # 5
    (5.0492, 0.555, 1.53391),
    (68.0528, 0.4, None),
    (-6.4843, 0.866, 1.53391),
    (-1.3472, 0.113, None),
    (-2.0734, 0.45, 1.63351),  # 10
    (-3.6255, 0.238, None),
    (-90.5233, 0.603, 1.53391),
    (1.5446, 0.7, None),
    (INF, 0.11, 1.51633),
    (INF, 0.085, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8941928B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
