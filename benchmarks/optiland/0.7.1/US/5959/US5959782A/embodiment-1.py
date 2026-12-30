"""Wide-field microscope eyepiece with its imaging lens, 23.323 mm, 80 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 5.1367e-06, -2.8994e-09, 3.5052e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (114.134, 10.2575, 1.51633),  # 1
    (-76.513, 3.5274, 1.62004),
    (-267.367, 23.3723, None),
    (INF, 76.57, 1.56883),
    (INF, 1.0, None),  # 5
    (INF, 110.748, 1.56883),
    (INF, 1.5, None),
    (184.821, 5.3397, 1.80518),
    (-79.457, 4.5842, 1.51633),
    (39.37, 23.0322, None),  # 10
    (INF, 11.9133, None),
    (-81.9257, 11.4015, 1.49241),
    (-29.4032, 0.5, None),
    (81.9249, 16.8972, 1.60311),
    (-32.5702, 4.6652, 1.76182),  # 15
    (-65.098, 0.5, None),
    (31.5835, 10.04, 1.7725),
    (101.004, 17.5, None),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5959782A/embodiment-1")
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
out["f_eyepiece"] = focal_length(build(ROWS[7:18], first=8))
out["f_rear"] = focal_length(build(ROWS[10:18], first=11))
print(json.dumps(out))
