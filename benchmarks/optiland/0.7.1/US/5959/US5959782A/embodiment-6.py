"""Wide-field microscope eyepiece with its imaging lens, 21.576 mm, 80 degrees. Optiland 0.7.1.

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
    14: (0.0, 4.0895e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (98.1138, 5.0, 1.51633),  # 1
    (-76.8753, 2.5, 1.6398),
    (-296.5445, 61.365, None),
    (INF, 59.0, 1.56883),
    (INF, 1.0, None),  # 5
    (INF, 62.0, 1.56883),
    (INF, 1.35, None),
    (47.4956, 4.8058, 1.80518),
    (-494.1686, 2.5, 1.51633),
    (21.3667, 31.4509, None),  # 10
    (-42.0, 7.0, 1.7725),
    (-27.9589, 0.5, None),
    (-71.6099, 5.0, 1.49241),
    (-53.714, 0.5, None),
    (39.9442, 3.0, 1.76182),  # 15
    (22.469, 13.0, 1.60311),
    (-602.3443, 0.5, None),
    (26.5134, 8.0, 1.7725),
    (90.9036, 17.5, None),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5959782A/embodiment-6")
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
