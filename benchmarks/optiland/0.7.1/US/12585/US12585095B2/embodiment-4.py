"""Small fast projection lens f/1.1, 4.6 mm, embodiment 4. Optiland 0.7.1.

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
    1: (-0.5946, -0.001373, 0.003537, -0.001782, 0.0004467, -4.763e-05, 0.0),
    2: (-5.0, -0.005138, 0.0005113, -0.001237, 0.0002329, -1.36e-05, 0.0),
    3: (-0.8897, 0.06499, -0.01784, 0.02458, -0.008543, 0.0009564, 0.0),
    4: (-2.731, -0.06416, 0.02879, 0.002784, -0.0002896, -0.000375, 6.652e-05),
    5: (0.6575, -0.02162, 0.005317, -0.001955, 0.0004556, -0.0001065, 1.205e-05),
    6: (-5.005, -0.03582, 0.008991, -0.002436, 0.0004038, -4.095e-05, 1.853e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.681, 1.986, 1.545),  # 1
    (31.18, 1.156, None),
    (-1.082, 0.392, 1.636),
    (-1.182, 0.065, None),
    (5.868, 1.733, 1.636),  # 5
    (8.309, 0.771, None),
    (INF, 0.7, 1.516),
    (INF, 0.2, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12585095B2/embodiment-4")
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
