"""Wide projection television lens with a cooled tube, 103.9 mm F/1.11. Optiland 0.7.1.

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
DISTANCE = 940.1061  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.4167e-07, -2.2352e-11, 9.7419e-15, -1.9587e-18),
    6: (0.0, 1.6171e-07, -1.7475e-10, 5.9843e-14, -1.3108e-17),
    7: (-1.0, -2.28e-06, 1.9485e-10, -6.5121e-14, 1.2473e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (223.029, 11.0, 1.4938),  # 1
    (-491.036, 90.0, None),
    (93.718, 24.0, 1.62286),
    (-110.115, 3.0, None),
    (-87.097, 5.0, 1.59501),  # 5
    (-144.756, 56.0, None),
    (-48.366, 5.0, 1.4938),
    (INF, 5.0, 1.45),
    (INF, 8.0, 1.51872),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4564269A/example-2")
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
