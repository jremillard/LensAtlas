"""Wide-angle lens, 4 elements, 1.05 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    4: (-0.9823, -0.0297, -0.0253, 0.0111, 0.00684, 0.00421, 0.000615, -0.000561, -0.000812),
    5: (-1.0, -0.0477, 0.0485, -0.0067, 0.00786, -0.00317, -0.00161, -0.000301, 0.000418),
    6: (-1.0, -0.102, 0.176, 0.149, -0.133, -0.402, -0.534, -0.0901, 2.22),
    8: (-1.0, -0.0683, 0.0165, 0.0262, 0.0256, -0.00268, -0.0316, -0.0296, 0.0465),
    9: (-1.0, -0.0437, 0.0931, -0.026, -0.0254, 0.00973, 0.00693, 0.00175, -0.00208),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (44.54, 2.0, 1.49),  # 1
    (25.0, 0.76, None),
    (200.0, 1.2, 1.53),
    (0.78, 1.61, None),
    (1.69, 2.12, 1.61),  # 5
    (7.58, 0.16, None),
    (INF, 0.23, None),
    (4.29, 2.0, 1.53),
    (-1.22, 1.0, None),
    (INF, 0.5, 1.52),  # 10
    (INF, 0.52, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8184384B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[8:-1])
print(json.dumps(out))
