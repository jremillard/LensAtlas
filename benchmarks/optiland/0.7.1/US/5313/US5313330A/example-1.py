"""Zoom projector lens 97 to 187 mm, F/6, with plastic aspheres, for a flat display. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (105.3189, 10.185),
    2: (7.0, 108.5023),
    3: (42.2847, 49.4623),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.4939e-07, -7.5779e-12, 6.3058e-15, -7.5592e-18, 3.2205e-21, -2.4317e-25),
    4: (-1.0, -4.0243e-07, 2.6883e-10, 9.3864e-14, -6.0836e-17, -6.1237e-20, -4.4125e-23),
    5: (0.0, -4.2811e-07, 2.2767e-10, -1.811e-14, -3.0029e-17, -4.1024e-20, -4.5638e-23),
    8: (0.0, -3.8878e-07, -7.3047e-11, -6.4535e-14, 4.1473e-17, 2.1631e-20, -3.9818e-23),
    12: (0.0, -4.8791e-07, 2.326e-10, -3.1838e-13, 1.5959e-16, 6.3956e-19, -7.1293e-22),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (147.7706, 8.3, 1.49354),
        (47.949, 48.0, None),
        (-116.576, 5.0, 1.49354),
        (6789.2319, 0.33552, None),  # 5
        (254.8877, 11.09166, 1.7343),
        (-726.3653, d7, None),
        (104.6865, 24.0, 1.49354),
        (-132.295, 26.74812, None),
        (-131.2653, 8.6, 1.7343),  # 10
        (135.7989, 0.9, None),
        (251.3018, 29.12239, 1.49354),
        (-60.0909, d13, None),
        (INF, 5.0, 1.52458),
        (INF, -100.0, None),  # 15
        (INF, 274.98691, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5313330A/example-1")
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
