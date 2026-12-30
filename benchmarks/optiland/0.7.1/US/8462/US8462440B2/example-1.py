"""Wide-angle lens, 14 elements, 1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.669359, -0.026, -0.0348578, 0.00637046, -0.0545424),
    25: (5.4847, -0.0189495, 0.00481412, -0.00922734, -0.101663),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.48, 0.14, 1.59282),  # 1
    (1.865, 0.58, None),
    (2.041, 0.14, 1.497),
    (1.436, 0.92, None),
    (2.369, 0.14, 1.43875),  # 5
    (0.752, 0.77, None),
    (4.71, 0.35, 1.92286),
    (1.54, 0.45, None),
    (3.352, 0.35, 1.91082),
    (-7.811, 0.28, None),  # 10
    (-84.07, 0.14, 1.801),
    (1.446, 0.33, 1.72047),
    (-2.619, 0.07, None),
    (-2.765, 0.35, 1.618),
    (0.749, 0.4, 1.65412),  # 15
    (-2.906, 0.51, None),
    (INF, 0.04, None),
    (6.257, 0.17, 1.834),
    (1.5, 0.03, None),
    (1.25, 0.4, 1.497),  # 20
    (-0.682, 0.14, 1.834),
    (-52.074, 0.01, None),
    (5.967, 0.36, 1.497),
    (-0.921, 0.01, None),
    (-2.299, 0.19, 1.71736),  # 25
    (-1.883, 2.82, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462440B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
