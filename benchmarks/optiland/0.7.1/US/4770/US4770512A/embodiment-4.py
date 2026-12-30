"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 9.7754e-07, 1.2012e-10, -3.4164e-15, -5.2452e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (156.0642, 11.2814, 1.618),  # 1
    (89.4227, 52.0924, None),
    (-466.0466, 13.8049, 1.48749),
    (-240.7466, 6.9012, None),
    (228.576, 17.9905, 1.80518),  # 5
    (INF, 8.5576, 1.66998),
    (96.7506, 47.5796, None),
    (94.3638, 25.1225, 1.816),
    (-255.3891, 0.7329, None),
    (-12303.5912, 5.0454, 1.5927),  # 10
    (105.6125, 14.8167, None),
    (INF, 13.9409, None),
    (-72.4298, 8.773, 1.504),
    (-119.3873, 10.0162, None),
    (-98.7983, 5.8771, 1.84666),  # 15
    (356.366, 25.243, 1.7725),
    (-94.6352, 0.3451, None),
    (23665.8076, 16.563, 1.7725),
    (-116.6842, 130.767608, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4770512A/embodiment-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
