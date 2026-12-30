"""Camera lens, 5 elements, 23.6 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.258878, -0.0001286995, 3.754987e-06, -5.714172e-10, -3.407478e-10),
    2: (0.031273, -5.969693e-05, 2.782567e-06, 3.331902e-08, -7.266404e-10),
    9: (-0.3936861, -0.0001560224, -4.096215e-06, -2.393804e-08, -7.476841e-11),
    10: (-0.2076911, -4.92133e-05, -1.204118e-06, 3.382548e-08, 1.068403e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-21.838, 1.0, 1.5168),  # 1
    (-26.27, 0.1, None),
    (10.564, 3.3, 1.7725),
    (-95.303, 0.32, None),
    (-57.0, 0.81, 1.78471),  # 5
    (15.588, 3.15, None),
    (33.034, 2.0, 1.80501),
    (-47.655, 7.39, None),
    (-5.016, 1.1, 1.49023),
    (-7.992, 6.752465, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6088172A/embodiment-3")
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
