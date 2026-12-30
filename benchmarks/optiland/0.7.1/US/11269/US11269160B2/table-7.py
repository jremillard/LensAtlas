"""Camera lens, 7 elements, f/1.45. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.000145, -9.21e-07, 3.86e-09),
    6: (0.0, -0.000266, -2.74e-06, -1.57e-10),
    14: (0.0, -3.42e-05, 5.8e-08, -1.51e-10),
    15: (0.0, 2.56e-05, 3.35e-08, 1.96e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.452, 6.869, 1.773),  # 1
    (72.243, 0.1, None),
    (20.0, 3.123, 1.517),
    (9.181, 1.977, None),
    (13.973, 3.508, 1.822),  # 5
    (7.921, 2.934, None),
    (INF, 3.647, None),
    (-11.656, 3.94, 1.803),
    (-13.614, 0.1, None),
    (31.021, 5.152, 1.804),  # 10
    (-14.842, 0.0, None),
    (-14.842, 1.2, 1.741),
    (25.364, 2.476, None),
    (26.145, 7.673, 1.694),
    (-16.889, 3.0, None),  # 15
    (INF, 0.4, 1.517),
    (INF, 3.0, None),
    (INF, 0.5, 1.517),
    (INF, 10.403, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11269160B2/table-7")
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
