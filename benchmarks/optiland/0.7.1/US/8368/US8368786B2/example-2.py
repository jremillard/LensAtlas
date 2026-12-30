"""Miniature camera lens, 4 elements, 2.795 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.970486
DISTANCE = 1000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.65717, 0.003828, 3.7836, -27.872, 90.731, 5.7728, -445.66, -850.72, 6447.4, -8016.3),
    4: (6.193, 0.32777, -2.2506, 27.026, -122.23, 363.61, -341.53, 36.496, -1.5282, -213.54),
    5: (-6.2923, -0.61202, -0.49616, -4.3802, 86.579, -603.56, 1529.7, -1340.1, 81.939, -172.11),
    8: (9.0315, -0.069099, 0.21782, -0.52328, 0.56027, -0.33684, 0.116, -0.021794, 0.0019364, -5.5582e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.764, 0.339, 1.51),  # 1
    (INF, 0.3, 1.52),
    (INF, 0.05, 1.57),
    (2.066, 0.354, None),
    (-2.349, 0.063, 1.51),  # 5
    (INF, 1.038, 1.52),
    (INF, 0.419, 1.57),
    (40.295, 0.051, None),
    (INF, 0.12, None),
    (INF, 0.4, 1.4714),  # 10
    (INF, 0.046, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8368786B2/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f_b1"] = focal_length(build(ROWS[0:4], first=1))
out["f_b2"] = focal_length(build(ROWS[4:8], first=5))
lens = build(ROWS, angle=31.001)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
