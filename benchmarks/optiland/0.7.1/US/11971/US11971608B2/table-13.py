"""Camera lens, 7 elements, 8.44 mm, f/4.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.1953, 0.00081699, -5.3448e-05, 1.1829e-06, -1.3164e-08, 1.1968e-10),
    2: (-1.7777, 0.0015885, -9.3414e-05, 1.3828e-06, -7.0601e-08, 5.3157e-11),
    9: (0.1786, 1.9528e-05, 9.712e-08, -1.1842e-08, 2.243e-10, -3.468e-12),
    12: (73.4567, 0.0004086, 2.9432e-06, -3.1098e-07, 1.8866e-08, -1.0747e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.9, 1.78, 1.81),  # 1
    (3.7, 8.15, None),
    (-15.4, 3.1, 1.49),
    (15.0, 3.84, 1.88),
    (-42.7, 0.1, None),  # 5
    (INF, 0.1, None),
    (18.3, 2.0, 1.62),
    (-26.5, 0.19, None),
    (12.0, 3.2, 1.62),
    (-13.2, 1.85, 1.76),  # 10
    (6.6, 3.0, 1.74),
    (46.0, 2.7, None),
    (INF, 0.55, 1.52),
    (INF, 2.1, None),
    (INF, 0.4, 1.52),  # 15
    (INF, 2.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11971608B2/table-13")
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
# From surface 12, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))
