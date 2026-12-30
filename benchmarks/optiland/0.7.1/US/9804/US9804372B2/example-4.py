"""Camera lens, 9 elements, 29.02 mm, f/3.6. Optiland 0.7.1.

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
    2: (-0.966626, 5.74673e-05, 1.39554e-06, -4.71623e-08, 2.23239e-10),
    13: (-6.2351, -4.93924e-05, -1.61181e-07, -1.33657e-09, -2.49433e-11),
    14: (0.620925, 5.48865e-05, -9.5389e-08, -2.28298e-10, -1.68527e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.704, 0.7, 1.55332),  # 1
    (11.509, 0.77, None),
    (-119.484, 0.94, 1.85478),
    (-39.215, 5.0, None),
    (-26.95, 0.6, 1.7725),  # 5
    (-79.036, 1.46, None),
    (INF, 10.97, None),
    (19.248, 3.83, 1.52249),
    (-34.893, 4.18, None),
    (-21.218, 0.7, 1.85478),  # 10
    (-139.045, 2.29, 1.497),
    (-24.26, 0.15, None),
    (39.372, 5.01, 1.55332),
    (-17.335, 4.01, None),
    (-262.821, 1.1, 1.95906),  # 15
    (-79.554, 0.7, 1.60311),
    (16.537, 30.21, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9804372B2/example-4")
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
