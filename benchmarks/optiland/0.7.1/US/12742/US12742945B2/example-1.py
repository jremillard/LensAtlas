"""US12742945B2/example-1: wide-angle lens, 11 elements, 5.59 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 5.59 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.212, 2.0, (1.91082, 35.3)),  # 1
    (12.305, 9.23, None),
    (23.956, 1.09, (1.854, 40.4)),
    (12.069, 3.85, None),
    (32.411, 1.09, (1.90043, 37.4)),  # 5
    (9.048, 4.18, (1.85478, 24.8)),
    (14.719, 7.49, None),
    (INF, 13.0, (1.51633, 64.1)),
    (INF, 2.0, None),
    (14.807, 0.8, (2.001, 29.1)),  # 10
    (9.141, 4.0, (1.62004, 36.3)),
    (-32.731, 1.0, None),
    (INF, 2.0, None),  # 13: stop
    (INF, 13.0, (1.51633, 64.1)),
    (INF, 1.97, None),  # 15
    (50.909, 0.97, (2.001, 29.1)),
    (19.691, 3.01, (1.497, 81.5)),
    (-30.051, 0.0, None),
    (12.552, 6.53, (1.43875, 94.7)),
    (-16.148, 0.3, None),  # 20
    (-17.94, 3.21, (1.59522, 67.7)),
    (-11.478, 0.86, (2.001, 29.1)),
    (-80.041, 2.05, None),
    (INF, 11.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.0946957, -2.0028e-05, 1.39815e-07, -2.65465e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12742945B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
