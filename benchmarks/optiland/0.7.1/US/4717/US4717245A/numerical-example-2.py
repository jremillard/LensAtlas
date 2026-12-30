"""Camera lens, 11 elements, 100 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    5: (0.0, 0.003826, 6.521e-08, 4.881e-11, -1.684e-14, 4.549e-18),
    15: (0.0, -0.003846, 3.361e-08, 8.434e-11, -3.297e-14, 5.35e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (265.49, 9.81, 1.60311),  # 1
    (1254.83, 0.19, None),
    (168.21, 9.42, 1.6968),
    (522.76, 0.29, None),
    (INF, 7.69, 1.51742),  # 5
    (78.02, 15.0, 1.883),
    (280.28, 2.5, None),
    (1093.5, 5.19, 1.51742),
    (51.26, 17.88, None),
    (INF, 17.88, None),  # 10
    (-48.88, 3.86, 1.84666),
    (148.01, 25.5, 1.883),
    (-69.6, 3.15, None),
    (-60.14, 4.81, 1.80518),
    (INF, 0.29, None),  # 15
    (-401.91, 13.08, 1.883),
    (-99.27, 0.19, None),
    (3746.07, 12.69, 1.883),
    (-139.62, 0.96, None),
    (142.39, 8.85, 1.55963),  # 20
    (961.53, 74.4392, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4717245A/numerical-example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
