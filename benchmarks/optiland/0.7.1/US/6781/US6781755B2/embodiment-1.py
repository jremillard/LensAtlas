"""Telescope, 10 elements, angular magnification 10. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A6
    14: (-16.0, -2e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (68.243, 6.41, 1.51633),  # 1
    (294.705, 0.5, None),
    (79.914, 4.4, 1.51633),
    (139.868, 25.73, None),
    (-574.849, 3.0, 1.6398),  # 5
    (26.388, 5.3, 1.72342),
    (40.836, 28.0, None),
    (82.944, 4.6, 1.7725),
    (-1395.276, 50.0, None),
    (INF, 44.5, 1.56883),  # 10
    (INF, 2.0, None),
    (INF, 40.5, 1.56883),
    (INF, 38.35, None),
    (39.0, 4.5, 1.49176),
    (-53.0, 1.5, None),  # 15
    (22.0, 7.5, 1.58913),
    (-16.5, 1.7, 1.74077),
    (-42.0, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6781755B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
out["f_obj"] = focal_length(build(ROWS[0:9], first=1))
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
