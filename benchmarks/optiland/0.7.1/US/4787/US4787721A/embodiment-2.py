"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -8.0812e-07, 4.1922e-11, 4.9406e-13, -4.8023e-16, 7.7604e-20),
    11: (0.0, 1.7571e-06, -1.6052e-09, 1.5277e-11, -2.2836e-14, 2.2169e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.479, 12.56, 1.7425),  # 1
    (127.449, 4.53, None),
    (-150.004, 4.82, 1.76182),
    (108.51, 6.43, None),
    (225.705, 4.43, 1.4914),  # 5
    (303.611, 3.0, None),
    (87.434, 9.07, 1.6405),
    (-138.442, 12.59, None),
    (1006.339, 6.04, 1.67003),
    (-98.621, 10.07, None),  # 10
    (-29.026, 4.53, 1.4914),
    (-222.004, 34.80801, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-2")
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
