"""Zoom viewfinder, angular magnification 0.3 to 0.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (2.8, 11.248, 1.0),
    2: (4.392, 2.968, 7.691),
    3: (2.422, 1.409, 11.229),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-25.12696, -0.001257878, -5.649316e-05, 0.0, 0.0),
    3: (-140.0, -0.004788486, 0.0004715623, -4.032126e-05, 1.127703e-06),
    4: (-4.641725, -0.00434519, 0.0004640355, -3.182307e-05, 8.434182e-07),
    5: (-29.19821, 0.0009407351, -7.973522e-05, 3.90565e-06, -8.93285e-07),
    12: (-19.85379, 0.002335661, -0.0001035986, 3.030414e-06, -6.659352e-08),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (29.528, 1.2, 1.492),  # 1
        (11.652, d2, None),
        (-100.0, 1.1, 1.492),
        (10.984, d4, None),
        (12.964, 1.74, 1.73077),  # 5
        (-10.458, 0.08, None),
        (-9.25, 0.08, 1.84666),
        (211.6, 2.23, 1.48749),
        (-7.04, d9, None),
        (INF, 13.8, 1.5168),  # 10
        (INF, 0.7, None),
        (8.015, 2.0, 1.492),
        (17.857, 2.24, None),
        (INF, 0.68, 1.5168),
        (INF, 0.0, None),  # 15
        (INF, 0.68, 1.5168),
        (INF, 1.91, None),
        (INF, 25.3, 1.5168),
        (INF, 1.94, None),
        (24.9, 3.2, 1.56883),  # 20
        (-8.52, 0.8, 1.72825),
        (-17.54, 17.69, None),
        (INF, 0.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5721638A/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
