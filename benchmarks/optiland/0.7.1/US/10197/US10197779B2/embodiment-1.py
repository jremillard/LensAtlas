"""US10197779B2/embodiment-1: wide-angle lens, 9 elements, 2 mm, f/2. Optiland 0.7.1.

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
    (24.64, 1.25, (1.7725, 49.6)),  # 1
    (10.334, 3.08, None),
    (13.519, 1.0, (1.95906, 17.5)),
    (7.083, 4.69, None),
    (8.181, 1.0, (1.76802, 49.2)),  # 5
    (3.33, 3.0, None),
    (-13.041, 0.6, (1.59522, 67.7)),
    (8.521, 6.87, (2.00069, 25.5)),
    (-15.485, 1.65, None),
    (INF, 1.1, None),  # 10: stop
    (5.634, 4.46, (1.497, 81.5)),
    (-5.636, 0.51, None),
    (-4.287, 0.4, (1.85478, 24.8)),
    (10.208, 2.72, (1.497, 81.5)),
    (-6.064, 0.33, None),  # 15
    (9.089, 3.52, (1.55332, 71.7)),
    (-7.138, 1.46, None),
    (INF, 1.6, (1.5163, 64.1)),
    (INF, 2.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.74182, 0.0, -5.36705e-05, 1.23192e-06, -3.06369e-09),
    6: (-1.16929, 1.39638e-03, -1.20156e-04, -1.51135e-06, 2.35477e-07),
    16: (-1.89973, -6.4575e-04, 2.02657e-05, -1.1409e-06, 1.46887e-08),
    17: (-0.798305, 7.08293e-04, -1.49882e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10197779B2/embodiment-1")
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
