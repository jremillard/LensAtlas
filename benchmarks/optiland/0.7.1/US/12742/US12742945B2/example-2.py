"""US12742945B2/example-2: wide-angle lens, 11 elements, 5.74 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 5.74 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.477, 1.94, (1.95375, 32.3)),  # 1
    (13.39, 10.1, None),
    (36.545, 1.05, (1.83481, 42.7)),
    (20.546, 3.0, None),
    (61.673, 1.05, (1.854, 40.4)),  # 5
    (9.845, 2.09, None),
    (11.893, 3.5, (1.85478, 24.8)),
    (14.071, 6.9, None),
    (INF, 13.25, (1.51633, 64.1)),
    (INF, 1.0, None),  # 10
    (18.144, 0.75, (1.91082, 35.3)),
    (10.52, 4.25, (1.5927, 35.3)),
    (-33.345, 1.0, None),
    (INF, 1.0, None),  # 14: stop
    (INF, 13.0, (1.51633, 64.1)),  # 15
    (INF, 1.72, None),
    (44.257, 0.94, (1.95375, 32.3)),
    (18.233, 3.15, (1.497, 81.5)),
    (-35.627, 0.0, None),
    (14.043, 6.91, (1.43875, 94.7)),  # 20
    (-17.502, 0.3, None),
    (-37.189, 4.08, (1.497, 81.5)),
    (-10.631, 0.83, (2.001, 29.1)),
    (-54.546, 4.27, None),
    (INF, 11.46, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 9.42786e-06, -1.81797e-07, 2.6038e-09, -9.7991e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12742945B2/example-2")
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
