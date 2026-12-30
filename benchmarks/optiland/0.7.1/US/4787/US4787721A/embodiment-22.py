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
    2: (0.0, 3.2404e-07, -3.4272e-10, 9.1758e-13, -8.4987e-16, 4.4392e-19),
    11: (0.0, 2.1077e-06, -1.7919e-09, 1.5665e-11, -2.4805e-14, 2.2141e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.0, 6.0, 1.4914),  # 1
    (60.0, 1.5, None),
    (49.144, 10.48, 1.7725),
    (171.328, 4.36, None),
    (-204.902, 4.9, 1.75),  # 5
    (111.46, 12.0, None),
    (84.82, 9.02, 1.713),
    (-230.989, 12.6, None),
    (1098.465, 18.73, 1.67),
    (-97.049, 9.5, None),  # 10
    (-29.316, 8.1, 1.4914),
    (-212.975, 27.39569, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-22")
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
