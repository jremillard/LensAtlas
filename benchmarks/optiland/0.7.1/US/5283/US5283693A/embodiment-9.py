"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (26.505, 55.168089),
    2: (12.817, 67.636545),
    3: (3.5, 83.665707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.5505e-05, 8.3879e-08, -2.4127e-09, 2.3757e-11, -8.0847e-14),
    4: (0.0, -1.1854e-05, 5.3054e-08, -1.4796e-09, 1.2514e-11, -5.1061e-14),
    5: (0.0, -1.1644e-06, 8.2535e-08, -1.6456e-09, 1.5146e-11, -6.1958e-14),
    7: (0.0, -2.2564e-05, 2.8631e-08, 4.071e-10, 9.4855e-12, 4.3296e-14),
    8: (0.0, 1.8334e-05, -5.5751e-08, 1.8495e-10, 2.0056e-11, 2.5087e-14),
    9: (0.0, -1.3083e-05, -3.1645e-07, 6.3373e-10, -1.0362e-12, -2.6952e-14),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-380.567, 1.459, 1.7856),  # 1
        (16.256, 6.026, None),
        (45.168, 3.215, 1.70055),
        (-123.671, d4, None),
        (18.125, 5.359, 1.58913),  # 5
        (-207.705, 5.668, None),
        (-56.432, 3.056, 1.84666),
        (88.57, 3.0, None),
        (-26.323, 2.781, 1.5168),
        (-16.275, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-9")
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
