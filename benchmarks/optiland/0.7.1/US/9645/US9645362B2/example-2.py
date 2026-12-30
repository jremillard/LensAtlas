"""Projection system with a curved mirror, 16 lenses, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.21  # no value depends on it
DISTANCE = 9.4  # of the object

POSITIONS = {  # d23, d26, d30, d33
    1: (6.678, 8.961, 3.403, -600.0),
    2: (4.0, 10.793, 4.248, -478.094),
    3: (9.332, 7.163, 2.546, -782.728),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (10.7205, 2.2599e-05, -3.6917e-08, 5.2139e-11, -1.583e-12, 0.0, 0.0),
    27: (0.0, -3.0294e-05, 2.4795e-08, 3.5116e-12, -5.491e-15, 0.0, 0.0),
    28: (0.0, -3.4688e-05, 3.3814e-08, -1.484e-11, 5.867e-15, 0.0, 0.0),
    31: (3.286, 9.4048e-06, 1.0286e-08, -2.0983e-11, 1.5102e-14, -3.9051e-18, 0.0),
    32: (-1.0, -4.2315e-06, 1.203e-08, -7.5394e-12, -5.859e-15, 9.2843e-18, -3.4672e-21),
    33: (-1.0, -3.5735e-08, 8.1044e-12, -1.1988e-14, 2.6318e-18, -3.3105e-22, 1.623e-26),
}  # fmt: skip


def rows(d23, d26, d30, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (INF, 27.908, 1.51633),  # 1
        (INF, 0.0, None),
        (35.294, 9.8, 1.497),
        (-85.567, 0.2, None),
        (33.124, 7.2, 1.497),  # 5
        (-301.905, 0.2, None),
        (64.998, 8.0, 1.51633),
        (-27.374, 1.2, 1.90366),
        (61.009, 0.2, None),
        (21.894, 6.7, 1.51633),  # 10
        (-30.792, 1.6, 1.8322),
        (48.42, 1.0, None),
        (26.724, 6.4, 1.54814),
        (-26.724, 0.615, None),
        (-59.344, 1.2, 1.7859),  # 15
        (29.247, 5.419, None),
        (INF, 6.1, None),
        (158.188, 4.6, 1.76182),
        (-35.477, 4.3, None),
        (67.005, 1.4, 1.79952),  # 20
        (37.995, 24.589, None),
        (48.661, 9.0, 1.60311),
        (473.356, d23, None),
        (-600.814, 7.0, 1.62299),
        (-68.918, 2.5, 1.80518),  # 25
        (-119.549, d26, None),
        (-245.455, 3.5, 1.53116),
        (117.002, 12.147, None),
        (-49.204, 2.8, 1.80518),
        (-155.067, d30, None),  # 30
        (-74.3, 3.5, 1.53116),
        (148.695, 114.289, None),
        (-62.079, d33, "mirror"),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645362B2/example-2")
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
