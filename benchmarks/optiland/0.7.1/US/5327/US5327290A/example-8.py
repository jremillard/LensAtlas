"""Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (10.766, 11.022583),
    2: (5.804, 27.51649),
    3: (2.495, 51.735357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.05548, -0.00015559, -5.1681e-07, -5.1738e-09, 2.4615e-10, -3.6511e-12),
    2: (-0.01455, -0.00011309, -6.6474e-08, 4.3833e-09, 2.5242e-11, 9.0965e-14),
    4: (0.219, 4.5339e-05, 1.583e-07, 5.1464e-10, 1.1085e-12, -2.8678e-14),
    5: (-0.02323, 5.173e-05, -9.1612e-08, 5.9152e-09, -3.4323e-11, 2.0409e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (64.806, 3.78, 1.84666),  # 1
        (30.499, 3.925, None),
        (48.115, 4.276, 1.5168),
        (-13.09, d4, None),
        (-184.203, 3.814, 1.5834),  # 5
        (-66.941, 6.076, None),
        (-11.248, 1.044, 1.7425),
        (-51.612, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-8")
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
