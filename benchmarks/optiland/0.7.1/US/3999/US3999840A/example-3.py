"""Camera lens, 13 elements, 13 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.3192e-06, 1.95593e-10, -3.74324e-13, 1.44546e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.341, 4.0, 1.64),  # 1
    (32.584, 13.145, None),
    (41.808, 3.0, 1.64),
    (31.301, 10.825, None),
    (76.838, 5.0, 1.80518),  # 5
    (154.018, 0.2, None),
    (101.77, 2.5, 1.7725),
    (20.599, 5.525, None),
    (25.164, 9.624, 1.7552),
    (152.475, 1.5, None),  # 10
    (INF, 1.8, 1.51633),
    (INF, 0.5, None),
    (14.142, 1.0, 1.883),
    (7.486, 3.0, None),
    (26.776, 5.891, 1.7552),  # 15
    (43.727, 7.0, 1.51633),
    (-10.62, 2.5, None),
    (-25.398, 4.788, 1.7552),
    (-915.785, 1.0, None),
    (-24.503, 1.0, 1.883),  # 20
    (36.421, 5.0, 1.48749),
    (-13.504, 0.1, None),
    (62.0, 4.5, 1.7725),
    (-37.307, 36.5, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3999840A/example-3")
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
out["bf"] = focus(lens)
print(json.dumps(out))
