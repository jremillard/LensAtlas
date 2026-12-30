"""Miniature camera lens, 5 elements, 4.644 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.6125

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.13735, -0.0013036, -0.0024955, -0.0018625, 0.0016362, 0.0018966, -0.003715),
    2: (19.838, 0.022024, -0.0040466, -0.0031273, -0.0052809, -0.014438, 0.0018082),
    4: (-3.3496, -0.05259, 0.063796, -0.03578, -0.024538, -0.029979, 0.037822),
    5: (-5.3443, 0.029361, 0.041589, -0.014496, -0.018974, 0.0092883, -0.00071841),
    6: (-24.906, -0.028092, 0.0006297, 0.024347, 0.0051055, 0.0019818, -0.0038256),
    7: (0.91778, -0.011965, 0.00060936, 5.6509e-05, 0.0018772, 0.00092145, 0.00015745),
    8: (-0.032381, -0.018659, 0.022732, 0.0028373, -0.0021079, 0.00037337, 8.3156e-05),
    9: (-2.6643, -0.080075, 0.027407, -0.0016951, 8.7135e-05, -3.6247e-05, 5.2211e-07),
    10: (-29.994, -0.041731, 0.007026, -7.5662e-05, -0.00012628, 2.2481e-05, -1.3539e-06),
    11: (-12.896, -0.029764, 0.0042341, -0.00070746, 8.4266e-05, -6.3061e-06, 2.2426e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.11, 0.71, 1.5447),  # 1
    (-12.785, 0.02, None),
    (INF, 0.065, None),
    (4.589, 0.3, 1.632),
    (1.796, 0.41, None),  # 5
    (-11.62, 0.71, 1.5447),
    (-2.78, 0.655, None),
    (-1.739, 0.71, 1.5447),
    (-1.083, 0.54, None),
    (-3.659, 0.45, 1.5447),  # 10
    (2.252, 0.6, None),
    (INF, 0.145, 1.51633),
    (INF, 0.385, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US8659838B2/example-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[10:-1])
lens = build(ROWS, angle=37.004)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
