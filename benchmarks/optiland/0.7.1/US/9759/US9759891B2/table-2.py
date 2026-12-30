"""Wide-angle lens, 6 elements, 3.623 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (0.0, 0.000579212, 0.000475295, 4.5e-05, 9.38e-06, -7.29e-18, -5.76e-20, -4.55e-22),
    6: (0.0, 0.004035, 0.000509, 2e-05, 1.67e-05, -7.31e-18, -5.77e-20, -4.55e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.994, 0.8, 1.770652),  # 1
    (4.0, 3.539, None),
    (5.626, 2.716, 1.772499),
    (3.878, 0.781, None),
    (30.784, 1.825, 1.509908),  # 5
    (-5.515, 0.1, None),
    (INF, 0.915, None),
    (-11.008, 2.598, 1.496928),
    (-3.68, 3.086, None),
    (10.274, 0.8, 1.899603),  # 10
    (4.61, 3.075, 1.748955),
    (237.648, 4.266, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9759891B2/table-2")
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
