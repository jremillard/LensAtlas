"""Endoscope objective, 6 elements, 0.759 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.038  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.09895, -0.019271, 0.065321),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.7317, 0.25, 1.8061),  # 1
    (0.6946, 0.28, None),
    (2.0912, 0.3256, 1.92286),
    (8.5982, 0.03, None),
    (INF, 0.3, 1.523),  # 5
    (INF, 0.03, None),
    (INF, 0.045, None),
    (-0.6157, 0.612, 1.816),
    (-0.8459, 0.04, None),
    (2.4281, 0.3, 1.92286),  # 10
    (0.972, 0.7, 1.72916),
    (-2.5764, 0.04, None),
    (1.3415, 0.5244, 1.51633),
    (21.8823, 0.282, None),
    (INF, 0.4, 1.51633),  # 15
    (INF, 0.5, 1.51633),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564406B2/example-5")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
