"""Zoom lens for a camera, 9 elements, 153.7 to 296.2 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (16.776, 14.403, 28.7985),
    2: (22.304, 6.548, 57.2092),
    3: (25.867, 1.875, 85.0464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -8.8605e-06, 5.9406e-09, -1.0728e-10, 5.2575e-13, -9.0447e-16, -2.8885e-19, 5.3635e-22),
    16: (0.0, -8.4751e-07, -1.0095e-08, 8.0736e-10, -1.5887e-13, -6.5737e-14, -3.9966e-16, 9.8706e-18),
    19: (0.0, -9.9933e-06, 1.2268e-08, -2.7224e-10, 3.4258e-12, 1.3922e-14, -1.828e-16, -2.8732e-18),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (46.686, 11.1, 1.7545),  # 1
        (-345.999, 3.2, None),
        (-233.734, 2.5, 1.84666),
        (130.104, d4, None),
        (INF, 2.81, None),  # 5
        (-3000.03, 1.5, 1.48749),
        (74.051, 0.1, None),
        (33.273, 3.79, 1.5927),
        (36.365, 4.36, None),
        (-4379.242, 1.65, 1.84666),  # 10
        (71.395, 9.9, 1.58144),
        (-35.758, 4.994, None),
        (INF, d13, None),
        (-72.87, 1.5, 1.878),
        (20.034, 0.13, None),  # 15
        (20.584, 10.6, 1.67339),
        (-17.57, 0.26, None),
        (-16.447, 1.5, 1.878),
        (-100.155, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-22")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
