"""Document scanner lens, 6 elements, 26.349 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 281.44  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.73533e-05, -1.16154e-07, -7.05463e-08, 1.14037e-09),
    12: (0.0, -4.61916e-05, 1.2871e-07, -3.77397e-10, 6.42839e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.788, 3.065, 1.6779),  # 1
    (-47.673, 1.779, 1.7495),
    (13.457, 0.213, None),
    (INF, 0.8, None),
    (-36.767, 2.683, 1.5174),  # 5
    (-157.313, 0.1, None),
    (25.273, 4.879, 1.618),
    (-14.14, 7.062, None),
    (-10.034, 2.316, 1.5317),
    (-19.849, 9.715, None),  # 10
    (-16.413, 2.387, 1.5286),
    (-193.533, 2.086, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8885232B2/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
