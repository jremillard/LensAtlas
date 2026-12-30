"""Camera lens, 2 elements, 3.824 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.02677496, -0.003582283, 0.0004450087, -2.359879e-05),
    2: (4.195393, 0.05203218, -0.0006019565, 0.002687157, 0.00141409),
    4: (0.0885773, 0.007913814, 0.003195183, 0.0002726768, -2.037007e-06),
    5: (-0.940646, 0.008471107, 0.001139263, -0.001919901, 0.002143458),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.0, 1.5, 1.49194),  # 1
    (3.368, 0.8, None),
    (INF, 1.5, None),
    (4.782, 2.2, 1.49194),
    (-2.495, 0.0, None),  # 5
    (INF, 1.0, None),
    (INF, 1.95, 1.51633),
    (INF, 3.3574, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6222682B1/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["element_2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
print(json.dumps(out))
