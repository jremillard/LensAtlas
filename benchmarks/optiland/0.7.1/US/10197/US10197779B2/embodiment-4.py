"""US10197779B2/embodiment-4: wide-angle lens, 11 elements, 1.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1.5 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.469, 1.2, (1.83481, 42.7)),  # 1
    (9.786, 5.68, None),
    (24.865, 0.7, (1.88202, 37.2)),
    (7.378, 4.35, None),
    (80.368, 0.5, (1.804, 46.6)),  # 5
    (11.041, 6.9, None),
    (-27.683, 0.45, (1.713, 53.9)),
    (13.14, 0.63, None),
    (16.036, 0.45, (1.95906, 17.5)),
    (9.928, 3.91, (2.00069, 25.5)),  # 10
    (-16.6, 10.8, None),
    (INF, 0.47, None),  # 12: stop
    (20.01, 1.14, (1.4971, 81.6)),
    (-20.005, 0.5, None),
    (-14.518, 1.06, (1.48749, 70.2)),  # 15
    (-4.427, 0.45, (2.001, 29.1)),
    (85.011, 0.55, None),
    (14.918, 2.34, (1.497, 81.5)),
    (-75.49, 0.59, None),
    (14.013, 2.34, (1.55332, 71.7)),  # 20
    (-4.798, 9.98, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.926595, 1.74251e-04, -9.19603e-08, -6.18843e-09, 0.0),
    4: (-1.55179, 3.15057e-04, 6.87929e-06, 0.0, 0.0),
    13: (1.1674, 1.89852e-04, 4.3652e-04, -2.12647e-05, 8.21093e-07),
    14: (-2.35943, 6.47874e-04, 5.69574e-04, 0.0, 0.0),
    20: (-1.60281, -1.12845e-03, 6.14929e-06, 8.93187e-07, -4.26931e-08),
    21: (-1.8397, -1.11349e-03, -9.48115e-06, 2.37243e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10197779B2/embodiment-4")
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
