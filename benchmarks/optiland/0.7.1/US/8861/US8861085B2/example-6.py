"""Camera lens, 10 elements, 24.5 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 7.32644e-07, -6.31619e-08, 4.0631e-10, -1.8951e-12),
    20: (0.0, -2.72628e-05, 7.14587e-08, -1.82055e-09, 1.03238e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (63.729, 3.73, 1.51633),  # 1
    (154.249, 0.1, None),
    (67.16, 2.03, 1.744),
    (22.414, 3.97, None),
    (52.136, 3.57, 1.6516),  # 5
    (-452.984, 0.2, None),
    (31.951, 1.59, 1.60738),
    (11.308, 7.54, None),
    (-33.378, 2.5, 1.58313),
    (-46.627, 1.42, None),  # 10
    (30.194, 7.69, 1.84666),
    (85.014, 2.99, None),
    (INF, 1.0, None),
    (522.202, 2.89, 1.7725),
    (-23.193, 3.64, None),  # 15
    (-15.762, 1.8, 1.80518),
    (133.163, 0.45, None),
    (859.482, 3.2, 1.72916),
    (-19.477, 0.15, None),
    (-34.964, 2.54, 1.58313),  # 20
    (-17.848, 37.9, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8861085B2/example-6")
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
