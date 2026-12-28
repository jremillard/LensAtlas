"""US12742945B2/example-3: wide-angle lens, 11 elements, 3.85 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 3.85 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.681, 1.4, (2.001, 29.1)),  # 1
    (12.236, 11.23, None),
    (54.814, 0.76, (1.854, 40.4)),
    (9.538, 4.71, None),
    (91.244, 0.76, (1.883, 40.8)),  # 5
    (8.241, 5.63, (1.85478, 24.8)),
    (36.217, 7.12, None),
    (INF, 14.41, (1.51633, 64.1)),
    (INF, 1.9, None),
    (28.26, 0.78, (1.91082, 35.3)),  # 10
    (11.944, 2.8, (1.5927, 35.3)),
    (-26.153, 0.7, None),
    (INF, 1.21, None),  # 13: stop
    (INF, 14.41, (1.95375, 32.3)),
    (INF, 1.51, None),  # 15
    (16.501, 0.68, (1.90043, 37.4)),
    (12.163, 2.2, (1.43875, 94.7)),
    (-58.748, 1.76, None),
    (21.262, 3.26, (1.43875, 94.7)),
    (-14.448, 0.3, None),  # 20
    (-50.926, 3.13, (1.497, 81.5)),
    (-10.135, 0.6, (1.95375, 32.3)),
    (-59.88, 6.03, None),
    (INF, 11.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.078813, -3.1982e-05, 6.69832e-07, -4.82627e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12742945B2/example-3")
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
