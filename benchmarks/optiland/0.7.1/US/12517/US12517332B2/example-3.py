"""US12517332B2/example-3: wide-angle lens, 17 elements, -2.81 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = -2.81 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.242, 0.76, (2.00069, 25.5)),  # 1
    (6.44, 2.98, None),
    (7.884, 0.63, (1.8081, 22.8)),
    (4.565, 3.3, None),
    (18.508, 0.44, (1.58313, 59.4)),  # 5
    (3.146, 1.95, None),
    (INF, 6.31, (1.883, 40.8)),
    (INF, 0.2, None),
    (INF, 0.32, None),  # 9: stop
    (16.988, 0.63, (1.85478, 24.8)),  # 10
    (8.205, 3.53, (1.59522, 67.7)),
    (-7.283, 0.94, None),
    (12.557, 5.08, (1.59522, 67.7)),
    (-20.083, 0.13, None),
    (6.975, 3.94, (1.59522, 67.7)),  # 15
    (-20.791, 0.68, None),
    (-8.574, 0.76, (1.85478, 24.8)),
    (5.046, 1.99, None),
    (9.918, 4.95, (2.001, 29.1)),
    (-11.762, 0.39, None),  # 20
    (-19.009, 0.51, (1.738, 32.3)),
    (-147.5, 11.69, None),
    (611.726, 3.39, (2.00069, 25.5)),
    (-21.235, 1.49, None),
    (15.513, 3.19, (1.43875, 94.7)),  # 25
    (-12.3, 0.63, (1.66565, 35.6)),
    (-35.687, 8.91, None),
    (117.232, 0.63, (1.90366, 31.3)),
    (8.1, 3.27, (1.43875, 94.7)),
    (-11.698, 0.2, None),  # 30
    (13.599, 2.61, (1.48749, 70.2)),
    (-222.09, 0.2, None),
    (17.814, 3.05, (1.48749, 70.2)),
    (20.063, 15.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.93721e-03, -1.02958e-04, 1.04946e-05, -1.6085e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12517332B2/example-3")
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
