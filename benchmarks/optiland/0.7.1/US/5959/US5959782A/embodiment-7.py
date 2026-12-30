"""Wide-field microscope eyepiece with its imaging lens, 21.729 mm, 80 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    13: (0.0, -4.6022e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (95.6023, 5.0, 1.51633),  # 1
    (-76.6162, 2.5, 1.6398),
    (-316.2649, 61.207, None),
    (INF, 59.0, 1.56883),
    (INF, 1.0, None),  # 5
    (INF, 62.0, 1.56883),
    (INF, 1.35, None),
    (40.0728, 4.8058, 1.78472),
    (-247.145, 2.5, 1.6516),
    (23.9583, 31.4509, None),  # 10
    (-23.9123, 6.0, 1.7725),
    (-24.178, 0.5, None),
    (-1024.5037, 6.0, 1.52542),
    (-50.6901, 0.5, None),
    (37.7798, 3.0, 1.76182),  # 15
    (23.0, 13.0, 1.60311),
    (-7274.6882, 0.5, None),
    (28.8221, 8.0, 1.7725),
    (90.9036, 17.5, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5959782A/embodiment-7")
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
out["f_eyepiece"] = focal_length(build(ROWS[7:19], first=8))
out["f_rear"] = focal_length(build(ROWS[10:19], first=11))
print(json.dumps(out))
