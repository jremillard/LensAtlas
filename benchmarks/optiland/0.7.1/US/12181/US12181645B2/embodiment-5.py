"""Infrared camera lens, 3 elements, 3.56 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.00155, 0.004592, -0.007479, 0.008562, -0.003116),
    3: (0.0, 0.027, 0.005471, 0.023, -0.026, 0.014),
    4: (-6.218, -0.179, -0.014, 0.011, 0.098, -0.048),
    5: (-4.098, -0.243, 0.194, -0.168, 0.1, -0.0198),
    6: (-1.017, -0.155, 0.09, -0.027, 0.003043, -5.906e-05),
    7: (-7.641, -0.086, 0.033, -0.007236, 0.0005004, 3.299e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.18, None),  # 1
    (1.819, 1.25, 1.59),
    (4.725, 0.81, None),
    (-1.734, 0.74, 1.69),
    (-0.929, 0.06, None),  # 5
    (3.684, 0.5, 1.69),
    (1.103, 0.5, None),
    (INF, 0.3, 1.52),
    (INF, 0.28, None),
    (INF, 0.4, 1.52),  # 10
    (INF, 0.125, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12181645B2/embodiment-5")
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
