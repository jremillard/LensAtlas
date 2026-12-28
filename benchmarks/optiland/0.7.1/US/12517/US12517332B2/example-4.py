"""US12517332B2/example-4: wide-angle lens, 15 elements, -2.86 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = -2.86 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.242, 0.76, (1.90043, 37.4)),  # 1
    (4.008, 2.05, None),
    (5.555, 0.44, (1.854, 40.4)),
    (3.009, 2.0, None),
    (INF, 5.5, (1.883, 40.8)),  # 5
    (INF, 0.43, None),
    (INF, 0.32, None),  # 7: stop
    (-30.167, 0.63, (1.85478, 24.8)),
    (7.401, 3.03, (1.59522, 67.7)),
    (-5.087, 2.12, None),  # 10
    (12.999, 3.53, (1.59522, 67.7)),
    (-10.648, 0.13, None),
    (6.09, 3.49, (1.59522, 67.7)),
    (-108.693, 0.53, None),
    (-14.041, 0.76, (1.85478, 24.8)),  # 15
    (4.357, 2.12, None),
    (15.662, 3.41, (2.001, 29.1)),
    (-9.852, 11.45, None),
    (INF, 0.51, (1.738, 32.3)),
    (13.54, 2.59, None),  # 20
    (226.286, 2.48, (2.00069, 25.5)),
    (-18.842, 0.22, None),
    (11.937, 3.04, (1.43875, 94.7)),
    (-39.539, 8.91, None),
    (30.955, 0.63, (1.90366, 31.3)),  # 25
    (6.481, 4.68, (1.43875, 94.7)),
    (-18.151, 2.37, None),
    (9.458, 6.55, (1.48749, 70.2)),
    (-18.776, 0.2, None),
    (7.45, 1.17, (1.48749, 70.2)),  # 30
    (4.461, 13.65, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.97833e-04, -1.19457e-04, 1.99968e-05, -1.14524e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12517332B2/example-4")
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
