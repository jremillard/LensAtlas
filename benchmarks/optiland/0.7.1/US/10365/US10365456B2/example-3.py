"""Camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.014, -0.001, -0.064, 0.073, -0.069, 0.009),
    2: (0.0, -0.145, 0.239, -0.383, 0.286, -0.119, 0.015),
    3: (0.0, -0.258, 0.524, -0.639, 0.477, -0.17, 0.021),
    4: (-7.719, -0.12, 0.331, -0.348, 0.22, -0.046, 0.0),
    5: (0.0, -0.101, 0.012, -0.023, 0.022, -0.02, 0.022),
    6: (0.0, -0.047, -0.016, 0.012, -0.019, 0.024, -0.009),
    7: (-2.215, -0.027, 0.02, -0.019, 0.01, -0.002, -0.002),
    8: (-0.619, -0.023, 0.032, -0.011, -0.002, 0.004, 0.001),
    9: (0.052, 0.051, 0.014, 0.004, 0.003, 0.001, 0.0),
    10: (-0.35, 0.048, 0.017, 0.005, -0.004, 0.001, 0.0),
    11: (0.0, -0.092, -0.008, 0.015, -0.01, 0.002, 0.0),
    12: (0.0, -0.107, 0.017, -0.004, 0.0, 0.0, 0.0),
    13: (-15.289, -0.134, 0.022, 0.007, -0.003, 0.0, 0.0),
    14: (-8.51, -0.089, 0.023, -0.003, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.802, 0.54, 1.544),  # 1
    (13.001, 0.104, None),
    (4.169, 0.242, 1.635),
    (2.233, 0.301, None),
    (6.476, 0.398, 1.544),  # 5
    (-4.982, 0.347, None),
    (-1.252, 0.24, 1.635),
    (-1.895, 0.164, None),
    (-1.547, 0.242, 1.544),
    (-1.551, 0.1, None),  # 10
    (2.535, 0.554, 1.635),
    (2.455, 0.281, None),
    (2.075, 0.537, 1.544),
    (1.514, 0.252, None),
    (INF, 0.3, 1.517),  # 15
    (INF, 0.6, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10365456B2/example-3")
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
