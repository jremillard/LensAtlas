"""Zoom lens, 9 elements, 16.5 to 48.5 mm, f/3.6 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.83  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (24.623, 1.929, 2.57, 18.478),
    2: (12.307, 3.523, 9.174, 18.608),
    3: (1.945, 6.542, 12.983, 27.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.82901e-05, 5.59914e-07, -2.49332e-09, -1.69687e-12),
    4: (0.0, -4.15106e-05, 4.63524e-07, -2.3599e-09, -8.10383e-12),
    7: (0.0, -2.85555e-05, -4.14748e-07, 1.45925e-08, -2.67396e-10),
    8: (0.0, 3.82716e-05, -1.7598e-07, 8.03521e-09, -2.19847e-10),
    15: (0.0, 0.000394049, -1.40869e-05, 3.15461e-07, -3.54682e-09),
    16: (0.0, 0.000479138, -1.4256e-05, 3.19587e-07, -3.80219e-09),
    18: (0.0, -1.86196e-05, -3.619e-08, -1.3776e-10, 5.71478e-13),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (48.415, 1.0, 1.80401),  # 1
        (12.242, 6.578, None),
        (-450.0, 1.18, 1.69012),
        (48.882, 0.272, None),
        (25.802, 2.12, 1.84667),  # 5
        (54.936, d6, None),
        (12.665, 3.43, 1.58916),
        (-143.156, 2.042, None),
        (INF, 0.8, None),
        (48.945, 0.6, 1.72),  # 10
        (8.172, 4.82, 1.497),
        (-27.745, 0.8, None),
        (26.012, 1.67, 1.48749),
        (126.119, d14, None),
        (-94.289, 1.2, 1.7331),  # 15
        (18.443, d16, None),
        (-103.72, 1.85, 1.6935),
        (-45.536, d18, None),
        (INF, 2.0, 1.5168),
        (INF, 0.558, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9541768B2/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
