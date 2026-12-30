"""Projection lens, 4 elements, 160 mm, f/1.25. Optiland 0.7.1.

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
DISTANCE = 1292.77  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 5.46269e-08, 1.57482e-12, 3.48511e-17, 3.12891e-22),
    6: (-0.498055, 3.43615e-08, 7.36391e-14, 4.02593e-19, -2.85943e-22),
    7: (-1.18278, -2.53718e-07, 2.44998e-11, 1.86146e-16, 8.40878e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 7.0, 1.492),  # 1
    (INF, 155.0, None),
    (203.18, 28.0, 1.492),
    (-611.281, 1.0, None),
    (258.709, 18.0, 1.492),  # 5
    (-418.782, 153.0, None),
    (-81.913, 4.0, 1.492),
    (INF, 7.69, None),
    (INF, 10.0, 1.51633),
    (INF, -0.0001050839, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666261A/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
