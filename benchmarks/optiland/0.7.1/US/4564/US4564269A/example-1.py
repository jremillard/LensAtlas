"""Wide projection television lens with a cooled tube, 101.2 mm F/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 943.268  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.5396e-07, 2.2757e-13, -2.1205e-15, -9.044e-19),
    6: (0.0, -1.5389e-09, -2.5521e-11, 9.2353e-15, -6.0222e-18),
    7: (-1.0, -1.695e-06, -4.0698e-10, 3.1136e-13, -4.64e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (143.454, 11.0, 1.4938),  # 1
    (-1542.254, 68.0, None),
    (116.976, 20.0, 1.62286),
    (-110.914, 2.87, None),
    (-89.375, 5.0, 1.59501),  # 5
    (-127.071, 58.8, None),
    (-48.609, 5.0, 1.4938),
    (INF, 5.0, 1.45),
    (INF, 8.0, 1.51872),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4564269A/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
