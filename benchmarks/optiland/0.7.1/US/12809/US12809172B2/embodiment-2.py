"""Small projection lens for display glasses, 9 mm, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.253, 0.00174, -0.00014, 0.000236, -0.00025, 0.000139, -4.41e-05, 8.08e-06, -7.9e-07, 3.19e-08),
    2: (0.0, 0.00664, -0.0026, 0.000667, 7.19e-05, -0.00013, 4.61e-05, -8.13e-06, 7.22e-07, -2.54e-08),
    3: (-5.554, 0.00569, -0.00012, -0.00382, 0.00372, -0.00188, 0.000567, -0.000102, 1.02e-05, -4.25e-07),
    4: (-1.21, -0.0123, 0.00795, -0.00782, 0.00693, -0.00382, 0.0013, -0.000263, 2.89e-05, -1.35e-06),
    9: (-0.768, 0.0129, 0.00344, -0.00121, 0.000419, -0.00015, 3.75e-05, -5.45e-06, 4.3e-07, -1.43e-08),
    10: (-0.868, 0.00529, 0.0013, -0.00027, 5.92e-05, -1.54e-05, 2.55e-06, -2.39e-07, 1.2e-08, -2.5e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.484, 1.549, 1.553),  # 1
    (-24.383, 0.05, None),
    (3.131, 0.51, 1.856),
    (2.05, 1.193, None),
    (-10.419, 0.3, 1.705),  # 5
    (10.324, 0.187, None),
    (21.506, 0.993, 1.883),
    (-6.269, 1.431, None),
    (-1.735, 0.947, 1.896),
    (-2.631, 0.05, None),  # 10
    (9.154, 2.353, 1.742),
    (-37.372, 1.125, None),
    (INF, 0.11, 1.517),
    (INF, 1.209, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12809172B2/embodiment-2")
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
out["image"] = focus(lens)
print(json.dumps(out))
