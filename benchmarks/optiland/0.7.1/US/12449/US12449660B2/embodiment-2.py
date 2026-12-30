"""Headset eyepiece, 3 elements, 25.91 to 24.66 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d17
    1: (5.09, 1.083),
    2: (0.3, 5.873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-8.4795, -0.00010458, 1.9169e-06, -2.877e-08, 2.7359e-10, -1.5173e-12, 4.4962e-15, -5.4338e-18),
    3: (4.8915, -0.00010951, 1.3655e-06, -1.7617e-08, 1.5101e-10, -7.6414e-13, 2.0601e-15, -2.2155e-18),
    8: (1.3411, -8.0111e-05, 1.0501e-06, -7.051e-09, 2.6831e-11, -5.9221e-14, 7.2046e-17, -3.7869e-20),
    9: (3.4004, -9.5783e-07, 5.498e-08, -3.962e-10, 1.4457e-12, -2.9684e-15, 3.282e-18, -1.5342e-21),
    10: (1.3411, -8.0111e-05, 1.0501e-06, -7.051e-09, 2.6831e-11, -5.9221e-14, 7.2046e-17, -3.7869e-20),
    16: (1.3411, -8.0111e-05, 1.0501e-06, -7.051e-09, 2.6831e-11, -5.9221e-14, 7.2046e-17, -3.7869e-20),
    17: (3.4004, -9.5783e-07, 5.498e-08, -3.962e-10, 1.4457e-12, -2.9684e-15, 3.282e-18, -1.5342e-21),
}  # fmt: skip


def rows(d3, d17):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 12.0, None),  # 1
        (114.783, 5.251, 1.544),
        (-70.92, d3, None),
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),  # 5
        (INF, 0.1, 1.533),
        (INF, 8.559, 1.544),
        (-70.046, 3.787, 1.661),
        (-98.349, -3.787, "mirror"),
        (-70.046, -8.559, 1.544),  # 10
        (INF, -0.1, 1.533),
        (INF, -0.1, 1.533),
        (INF, 0.1, "mirror"),
        (INF, 0.1, 1.533),
        (INF, 8.559, 1.544),  # 15
        (-70.046, 3.787, 1.661),
        (-98.349, d17, None),
        (INF, 0.1, 1.533),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449660B2/embodiment-2")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
