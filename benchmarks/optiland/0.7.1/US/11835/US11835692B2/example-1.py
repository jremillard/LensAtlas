"""Camera lens, 6 elements, 49.57 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -4.12032e-05, -2.90015e-07, -4.67119e-09, 7.90646e-11, -9.2847e-13),
    10: (0.0, -2.41619e-05, -3.29146e-07, 1.91098e-10, -9.28593e-13, -2.29193e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.621, 4.2, 1.83481),  # 1
    (68.136, 0.18, None),
    (17.772, 6.7, 1.79952),
    (59.525, 1.1, 1.80518),
    (11.427, 5.27, None),  # 5
    (INF, 6.2, None),
    (-16.726, 0.9, 1.6727),
    (-29.829, 0.83, None),
    (-25.0, 2.95, 1.5311),
    (-18.373, 0.98, None),  # 10
    (280.004, 4.6, 1.734),
    (-34.002, 25.667112, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11835692B2/example-1")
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
