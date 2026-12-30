"""Zoom lens, 7 elements, 3.05 to 7.9 mm, f/0.98 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d7, d17
    1: (9.942, 7.54, 3.320646),
    2: (2.642, 4.289, 6.572595),
    3: (1.725, 0.624, 10.238254),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.3710183, -0.0003372856, 5.229652e-06, -4.895832e-07, 5.138015e-09),
    11: (-123.0702273, 3.418267e-05, 8.67364e-06, -4.641317e-07, 5.677795e-09),
}  # fmt: skip


def rows(d6, d7, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (17.735, 1.0, 1.83932),  # 1
        (5.948, 3.95, None),
        (-15.318, 0.8, 1.74678),
        (15.318, 0.75, None),
        (15.689, 2.92, 1.85504),  # 5
        (INF, d6, None),
        (INF, d7, None),
        (10.978, 4.9, 1.73234),
        (INF, 0.53, None),
        (12.34, 2.66, 1.57486),  # 10
        (-32.792, 0.19, None),
        (-40.095, 0.86, 1.85504),
        (9.395, 0.56, None),
        (13.27, 4.03, 1.71615),
        (-13.27, 1.0, None),  # 15
        (INF, 5.0, 1.51825),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6762887B2/embodiment-1")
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
