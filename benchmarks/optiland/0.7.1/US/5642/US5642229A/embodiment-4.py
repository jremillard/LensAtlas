"""Projection lens for a television tube, 140 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2842.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.367214, -7.709e-08, 1.83423e-11, -1.32171e-15, -9.20482e-20),
    2: (-1.518109, 2.89377e-08, 2.96698e-11, -2.03322e-15, 1.21392e-19),
    9: (25.199806, -8.85045e-07, 4.67624e-11, -4.70518e-15, 2.78671e-18),
    10: (10.616916, -9.67695e-07, 1.33904e-10, -1.48055e-14, 2.58483e-18),
    11: (-10.248675, -1.35128e-06, -3.40559e-10, 8.11296e-14, -2.85785e-17),
    12: (-0.178902, -1.17999e-06, -4.04064e-10, 9.37348e-14, -1.9972e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (134.257, 5.038, 1.492),  # 1
    (189.665, 25.374, None),
    (-309.769, 32.929, 1.5168),
    (-605.036, 11.951, None),
    (105.736, 27.0, 1.5891),  # 5
    (1384.415, 3.0, None),
    (406.721, 13.506, 1.5168),
    (-514.629, 20.0, None),
    (-340.815, 9.692, 1.492),
    (-236.8, 32.625, None),  # 10
    (203.886, 9.596, 1.492),
    (550.437, 18.729, None),
    (-68.54, 4.0, 1.5168),
    (-107.278, 8.061, None),
    (-95.0, 3.5, 1.62),  # 15
    (INF, 15.0, 1.3997),
    (INF, 7.0, 1.5374),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642229A/embodiment-4")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["p1_over_p0"] = None  # this program cannot calculate it
print(json.dumps(out))
