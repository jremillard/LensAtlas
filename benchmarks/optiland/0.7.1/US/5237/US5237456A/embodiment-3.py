"""Projection lens for a television tube, 134.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2877.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.9635e-07, -1.2315e-11, 3.2163e-15, -6.2724e-21),
    3: (0.0, -5.3202e-07, -1.0469e-11, -3.7458e-14, 3.694e-18),
    7: (0.0, -7.2188e-08, -5.4865e-11, 7.5315e-15, -2.1447e-19),
    11: (0.0, 2.5169e-07, -3.1203e-10, 2.1362e-13, -5.5256e-17),
    12: (0.0, -1.041e-06, 7.3614e-10, -2.6902e-13, 8.3176e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (112.386, 25.74, 1.49037),  # 1
    (338.825, 1.0, None),
    (76.436, 6.0, 1.49037),
    (77.164, 26.59, None),
    (-2557.699, 4.0, 1.58557),  # 5
    (69.258, 31.63, 1.49037),
    (464.659, 1.0, None),
    (99.844, 34.55, 1.58913),
    (-184.492, 19.63, None),
    (255.391, 10.0, 1.48928),  # 10
    (1010.03, 37.58, None),
    (-49.762, 5.0, 1.48874),
    (-60.0, 15.0, 1.4366),
    (INF, 10.3, 1.55206),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5237456A/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
