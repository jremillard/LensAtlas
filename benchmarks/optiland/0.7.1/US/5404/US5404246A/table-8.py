"""Projection television lens, 9 lenses, f = 224.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.697278, -8.95645e-09, 6.3918e-12, 1.31085e-16, 1.41669e-20),
    4: (5.0, 2.85974e-08, 8.45958e-12, -4.81453e-17, 3.63277e-20),
    15: (-4.855806, -3.0176e-07, -1.12892e-11, -1.97328e-16, -5.96707e-20),
    16: (-3.318269, -2.46958e-07, -1.3475e-11, 5.87953e-16, -6.14153e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (182.45451, 27.873801, 1.59149),  # 1
    (593.44481, 2.286111, None),
    (325.04759, 11.658987, 1.49413),
    (629.8184, 28.054937, None),
    (-3737.84804, 7.634789, 1.62421),  # 5
    (161.44717, 36.694293, None),
    (230.27617, 35.0, 1.59149),
    (-719.09399, 2.0, None),
    (-1049.01365, 4.0, 1.62421),
    (389.93816, 5.627485, None),  # 10
    (223.16635, 34.701033, 1.59149),
    (-4875.27084, 15.640048, None),
    (484.63235, 35.0, 1.59149),
    (-406.39555, 79.882204, None),
    (-288.03631, 14.451132, 1.49413),  # 15
    (-287.25613, 36.866788, None),
    (-117.88385, 6.622139, 1.62421),
    (INF, 15.5925, 1.40186),
    (INF, 11.0, 1.53968),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5404246A/table-8")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
