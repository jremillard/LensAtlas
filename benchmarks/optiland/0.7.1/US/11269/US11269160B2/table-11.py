"""Camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000158, 4.68e-07, -7.44e-10, 0.0),
    6: (0.0, -0.000263, 3.57e-07, -1.16e-08, 0.0),
    14: (0.0, -8.26e-06, -5.61e-09, 5.07e-11, 0.0),
    15: (0.0, 2.18e-05, -3.94e-09, 6.69e-11, 1.01e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (36.734, 8.0, 1.773),  # 1
    (189.071, 0.2, None),
    (18.422, 8.0, 1.785),
    (10.55, 2.981, None),
    (23.783, 3.345, 1.81),  # 5
    (9.58, 8.505, None),
    (INF, 3.62, None),
    (-57.018, 5.561, 1.729),
    (-24.7, 0.2, None),
    (31.009, 4.235, 1.729),  # 10
    (-31.148, 0.2, None),
    (-35.897, 1.2, 1.785),
    (25.276, 6.638, None),
    (31.303, 8.0, 1.67),
    (-22.378, 1.0, None),  # 15
    (INF, 0.4, 1.517),
    (INF, 19.556, None),
    (INF, 0.5, 1.498),
    (INF, 1.208, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11269160B2/table-11")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
