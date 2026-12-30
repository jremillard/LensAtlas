"""Document scanner lens, 6 elements, 26.071 mm, f/5.6. Optiland 0.7.1.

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
DISTANCE = 281.63  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.77071e-05, 6.8847e-07, -6.09547e-08, 1.06089e-09),
    12: (0.0, -0.000132931, 4.11198e-07, -1.60057e-09, 2.05348e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.251, 3.623, 1.6779),  # 1
    (-17.969, 1.5, 1.5317),
    (30.27, 0.116, None),
    (INF, 1.5, None),
    (-94.05, 2.496, 1.8467),  # 5
    (18.905, 0.2, None),
    (19.056, 10.0, 1.762),
    (-17.703, 4.0, None),
    (-9.086, 2.0, 1.5481),
    (-25.459, 7.147, None),  # 10
    (-15.442, 2.0, 1.5286),
    (-101.659, 2.289, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8885232B2/embodiment-3")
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
