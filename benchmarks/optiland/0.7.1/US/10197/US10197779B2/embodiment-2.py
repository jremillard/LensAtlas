"""US10197779B2/embodiment-2: wide-angle lens, 9 elements, 2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 2 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.739, 1.25, (1.7725, 49.6)),  # 1
    (11.637, 3.01, None),
    (14.589, 1.0, (1.95906, 17.5)),
    (8.566, 4.89, None),
    (8.545, 1.0, (1.76802, 49.2)),  # 5
    (3.33, 5.07, None),
    (-8.737, 0.6, (1.59522, 67.7)),
    (10.806, 5.67, (2.00069, 25.5)),
    (-14.548, 1.87, None),
    (INF, 1.1, None),  # 10: stop
    (5.558, 4.86, (1.497, 81.5)),
    (-5.56, 0.54, None),
    (-4.083, 0.4, (1.85478, 24.8)),
    (11.045, 2.71, (1.497, 81.5)),
    (-6.148, 1.24, None),  # 15
    (9.09, 3.98, (1.55332, 71.7)),
    (-7.14, 1.46, None),
    (INF, 1.6, (1.5163, 64.1)),
    (INF, 2.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.337697, 0.0, -6.93664e-05, 1.99836e-06, -2.02822e-08),
    6: (-1.03997, 1.46726e-03, -9.52085e-05, -1.69641e-06, 2.26511e-07),
    16: (-1.06802, -7.50562e-04, 2.07296e-05, -1.04976e-06, 1.28819e-08),
    17: (-0.665735, 6.1606e-04, -1.49996e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10197779B2/embodiment-2")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
