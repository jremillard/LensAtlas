"""Viewfinder, 5 elements, angular magnification 0.47 to 1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (1.005, 12.786),
    2: (8.4, 2.367),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.75969, -1.34854e-05, 8.30418e-09, 2.92583e-09, -1.40754e-11),
    2: (-351.146, -6.15704e-05, 9.40569e-07, -5.03263e-09, 8.44372e-12),
    3: (-0.54508, 6.25642e-05, 2.48782e-06, -2.43062e-08, 6.8118e-11),
    4: (-2.56267, -2.92764e-05, 3.99482e-05, -1.20998e-06, 2.15666e-08),
    5: (92.3758, -0.000141267, 1.43477e-05, -1.79426e-07, 1.22857e-09),
    9: (0.03788, 0.0, 0.0, -6.86433e-08, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (17.092, 6.064, 1.49186),  # 1
        (-80.832, d2, None),
        (-22.152, 1.4, 1.49186),
        (7.293, d4, None),
        (-179.056, 1.0, 1.49186),  # 5
        (33.414, 9.36, None),
        (INF, 0.5, 1.49186),
        (INF, 0.45, None),
        (21.5, 1.435, 1.49186),
        (-63.118, 10.0, None),  # 10
        (INF, 0.0, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5052787A/example-2")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
print(json.dumps(out))
