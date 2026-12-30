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
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.016, 0.007, -0.063, 0.073, -0.063, 0.012),
    2: (0.0, -0.141, 0.245, -0.369, 0.286, -0.125, 0.018),
    3: (0.0, -0.255, 0.526, -0.643, 0.474, -0.171, 0.021),
    4: (-10.034, -0.12, 0.324, -0.354, 0.22, -0.048, 0.0),
    5: (0.0, -0.103, 0.006, -0.028, 0.022, -0.02, 0.015),
    6: (0.0, -0.068, -0.026, 0.011, -0.018, 0.023, -0.009),
    7: (-2.42, -0.021, 0.032, -0.016, 0.011, 0.001, -0.001),
    8: (-0.992, -0.018, 0.029, -0.011, -0.001, 0.002, 0.0),
    9: (0.398, 0.067, 0.007, -0.002, 0.001, -0.001, 0.0),
    10: (-0.449, 0.041, 0.024, 0.005, -0.005, 0.0, 0.0),
    11: (0.0, -0.103, 0.004, 0.016, -0.011, 0.002, 0.0),
    12: (0.0, -0.118, 0.028, -0.003, 0.0, 0.0, 0.0),
    13: (-21.513, -0.141, 0.025, 0.004, -0.001, 0.0, 0.0),
    14: (-6.544, -0.087, 0.026, -0.005, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.004, 0.44, 1.544),  # 1
    (9.413, 0.102, None),
    (5.035, 0.22, 1.635),
    (2.52, 0.305, None),
    (4.272, 0.481, 1.544),  # 5
    (-18.245, 0.322, None),
    (-2.964, 0.262, 1.635),
    (-2.883, 0.125, None),
    (-2.348, 0.329, 1.544),
    (-1.975, 0.15, None),  # 10
    (5.085, 0.581, 1.635),
    (2.965, 0.516, None),
    (2.794, 0.5, 1.544),
    (1.494, 0.317, None),
    (INF, 0.3, 1.517),  # 15
    (INF, 0.503, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10365456B2/example-5")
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
