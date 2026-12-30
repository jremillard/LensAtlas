"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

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
    5: (0.0, -1.356e-06, -1.1639e-10, -1.8166e-13, -1.1967e-16, 7.3177e-20),
    9: (0.0, 9.9171e-07, -6.7905e-09, 2.7689e-11, -4.2806e-14, 2.8858e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (48.623, 12.27, 1.713),  # 1
    (170.332, 4.23, None),
    (-130.473, 4.53, 1.75),
    (170.773, 6.65, None),
    (-1652.891, 4.53, 1.4914),  # 5
    (302.195, 5.03, None),
    (88.476, 10.06, 1.6968),
    (-88.476, 34.01, None),
    (-29.707, 4.53, 1.4914),
    (-70.535, 29.1429, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-6")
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
