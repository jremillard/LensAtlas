"""US11892708B2/example-3: wide-angle lens, 12 elements, 4.74 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 4.74 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.204, 1.75, (2.001, 29.1)),  # 1
    (10.699, 10.58, None),
    (-78.044, 0.95, (2.001, 29.1)),
    (24.653, 4.81, None),
    (-14.061, 0.95, (1.91082, 35.3)),  # 5
    (-60.746, 1.47, None),
    (-43.27, 4.57, (2.00069, 25.5)),
    (-13.755, 1.5, (1.58313, 59.4)),
    (-14.442, 7.07, None),
    (INF, 13.0, (1.51633, 64.1)),  # 10
    (INF, 3.0, None),
    (INF, 0.5, None),  # 12: stop
    (40.25, 0.7, (1.8707, 40.7)),
    (12.989, 3.8, (1.54072, 47.2)),
    (-20.73, 0.25, None),  # 15
    (INF, 12.0, (1.51633, 64.1)),
    (INF, 1.5, None),
    (18.363, 3.55, (1.43875, 94.7)),
    (-20.988, 0.2, None),
    (-78.396, 0.85, (1.83481, 42.7)),  # 20
    (13.807, 3.95, (1.497, 81.5)),
    (-74.957, 0.3, None),
    (15.313, 0.75, (2.001, 29.1)),
    (9.426, 6.5, (1.497, 81.5)),
    (-65.349, 13.51, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 3.8208e-05, 1.00161e-07, -1.70767e-10, 4.27075e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892708B2/example-3")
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
