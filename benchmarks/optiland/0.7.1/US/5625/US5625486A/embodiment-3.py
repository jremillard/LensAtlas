"""Viewfinder, 0.41 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.6634, -0.0021656, 0.00016653, -7.0907e-06, 1.2728e-07),
    2: (0.625, 0.0014678, 0.00011002, -1.0114e-05, 3.6997e-07),
    4: (1.0393, -1.5526e-05, -1.3236e-06, 2.053e-08, -5.975e-10),
    5: (0.0, 6.0567e-05, 1.108e-06, 2.4841e-08, 2.2928e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.6585, 11.64, 1.49241),  # 1
    (-6.2126, 2.85, None),
    (INF, 17.539, None),
    (16.4143, 12.443, 1.49241),
    (-23.0257, 15.0, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5625486A/embodiment-3")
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
out["front"] = focal_length(build(ROWS[0:2], first=1))
out["eyepiece"] = focal_length(build(ROWS[3:5], first=4))
out["angular_magnification"] = None  # this program cannot calculate it
print(json.dumps(out))
