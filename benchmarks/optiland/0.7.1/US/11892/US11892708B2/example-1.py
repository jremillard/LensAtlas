"""US11892708B2/example-1: wide-angle lens, 12 elements, 4.78 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 4.78 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.245, 1.75, (2.001, 29.1)),  # 1
    (10.727, 8.36, None),
    (40.942, 0.95, (1.95375, 32.3)),
    (17.998, 5.62, None),
    (-14.473, 0.95, (1.883, 40.8)),  # 5
    (485.4, 2.55, None),
    (-30.711, 4.23, (2.00069, 25.5)),
    (-13.665, 0.59, None),
    (-12.726, 1.55, (1.58313, 59.4)),
    (-13.253, 6.9, None),  # 10
    (INF, 13.0, (1.51633, 64.1)),
    (INF, 3.0, None),
    (INF, 0.5, None),  # 13: stop
    (34.485, 0.7, (1.90043, 37.4)),
    (12.617, 3.8, (1.54072, 47.2)),  # 15
    (-19.342, 0.25, None),
    (INF, 12.0, (1.51633, 64.1)),
    (INF, 1.63, None),
    (13.588, 3.89, (1.43875, 94.7)),
    (-19.839, 0.2, None),  # 20
    (-41.411, 0.85, (1.83481, 42.7)),
    (9.542, 5.12, (1.497, 81.5)),
    (-25.605, 0.3, None),
    (23.211, 0.75, (1.90043, 37.4)),
    (13.141, 4.61, (1.497, 81.5)),  # 25
    (-73.713, 13.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.30939e-05, -1.46934e-08, 8.65575e-10, -1.57365e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892708B2/example-1")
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
