"""Small fast projection lens f/1.05, 4.6 mm, embodiment 6. Optiland 0.7.1.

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
    1: (0.1539, -0.001839, 0.00048, -0.0001134, -4.558e-06, 2.602e-06, 4.437e-08),
    2: (0.9999, 0.005828, -0.0003273, 3.526e-05, 2.648e-05, -1.142e-06, -2.602e-07),
    3: (-0.4537, 0.007969, 0.01253, 0.0003411, 2.982e-05, -5.299e-05, 0.0),
    4: (-2.834, -0.0506, 0.0197, -0.0004553, -0.0004578, 7.688e-05, 0.0),
    5: (0.6752, -0.01546, 0.00454, -0.0008779, 1.852e-05, 1.397e-05, -1.483e-06),
    6: (1.0, -0.02515, 0.004703, -0.0003567, 1.974e-06, -2.498e-06, 2.021e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.74, 1.716, 1.545),  # 1
    (15.67, 1.426, None),
    (-1.603, 0.557, 1.651),
    (-1.722, 0.103, None),
    (3.73, 1.762, 1.545),  # 5
    (5.753, 0.514, None),
    (INF, 0.7, 1.516),
    (INF, 0.2, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12585095B2/embodiment-6")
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
out["image"] = focus(lens)
print(json.dumps(out))
