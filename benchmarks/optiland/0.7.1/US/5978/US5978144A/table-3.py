"""Binocular telescope with a one-piece plastic prism, table III. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4
    4: (7.0894579, 0.0),
    10: (0.0, -0.0003556337),
    13: (-1.6862355, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (45.8471, 5.0, 1.492),  # 1
    (-30.7459, 0.5, None),
    (-29.6481, 2.5, 1.59),
    (-113.5992, 28.833, None),
    (INF, 16.0, None),  # 5
    (-4288.4306, 45.6, 1.492),
    (-94.0455, 2.5996, None),
    (INF, 6.65, None),
    (INF, 4.5001, 1.492),
    (-12.4266, 0.5, None),  # 10
    (-10.3558, 3.0, 1.567),
    (-21.8442, 0.5, None),
    (7.6874, 4.1336, 1.492),
    (INF, 11.3, None),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5978144A/table-3")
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
out["f_objective"] = focal_length(build(ROWS[0:4], first=1))
print(json.dumps(out))
