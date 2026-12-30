"""Zoom lens, 9 elements, 6.61 to 44.55 mm, f/3.26 to 5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d9, d12, d15, d17
    1: (0.7, 13.25, 0.1, 2.89, 5.43),
    2: (6.81, 7.94, 0.49, 11.43, 3.5),
    3: (13.68, 1.68, 0.96, 12.41, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.1738e-05, -2.24608e-08, 2.75549e-10, -2.05321e-12),
    4: (0.0, -9.11156e-05, 8.78426e-06, -1.22764e-07, 5.28096e-10),
    5: (0.0, -0.000385803, 4.49285e-06, 2.22686e-07, -3.14604e-09),
    11: (0.0, -0.00078065, -1.15675e-05, -4.74312e-07, 2.42119e-07),
    12: (0.0, 0.000650113, 9.15799e-07, 7.50956e-08, 3.30091e-07),
    16: (0.0, 0.000291274, -5.9547e-06, -2.42391e-06, 8.28202e-08),
    17: (0.0, 0.000244954, -2.01991e-05, -1.8155e-06, 6.89403e-08),
}  # fmt: skip


def rows(d3, d9, d12, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (24.02, 0.8, 1.92286),  # 1
        (16.572, 3.08, 1.6935),
        (-68.334, d3, None),
        (-21.83, 0.9, 1.83481),
        (8.126, 1.0, None),  # 5
        (12.507, 2.01, 1.92286),
        (-160.265, 0.44, None),
        (-27.89, 0.65, 1.883),
        (21.047, d9, None),
        (INF, 0.14, None),  # 10
        (5.061, 2.2, 1.497),
        (-13.544, d12, None),
        (7.03, 1.95, 1.51633),
        (49.126, 0.69, 1.6668),
        (3.499, d15, None),  # 15
        (23.559, 2.01, 1.6935),
        (-26.698, d17, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7755848B2/example-8")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
